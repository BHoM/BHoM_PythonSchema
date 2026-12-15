using System.ComponentModel;
using System.Text.RegularExpressions;
using PythonSchemaGeneration.Mapping;
using PythonSchemaGeneration.Reporting;
using System.Text;

namespace PythonSchemaGeneration.Emission
{
    public static class OutputWriter
    {
        /***************************************************/

        private static readonly UTF8Encoding m_Utf8 = new UTF8Encoding(false);

        //The `N of a generic class is written _N in its file name
        private static readonly Regex m_GenericSuffix = new Regex(@"_(\d+)$");

        /***************************************************/

        [Description("Returns the folder the package is written into, which holds BH and bhom_schema (src), from the --output option, which may also name the "
            + "bhom_schema folder itself. Generator calls it once per run.")]
        public static string OutputRoot(string output)
        {
            string trimmed = output.TrimEnd('/', '\\');
            return Path.GetFileName(trimmed) == TypeRegistry.RootPackage ? Path.GetDirectoryName(trimmed) ?? "." : trimmed;
        }

        /***************************************************/

        [Description("Returns the bhom_schema folder under the output root, which holds the support package, _version.py and the type index.")]
        public static string PackageFolder(string root)
        {
            return Path.Combine(root, TypeRegistry.RootPackage);
        }

        /***************************************************/

        [Description("Writes the rendered modules under the output root (BH/oM/...), with no __init__.py, and the other generated files given by relative path (the "
            + "type index), skipping files whose text is unchanged, and returns the number of files written. With cleanRedundant it first deletes the generated "
            + "class files under BH that this run did not write, of the assemblies it wrote (only those in cleanAssemblies when given). Only files that the type index "
            + "lists are ever deleted, so hand-written files are never touched. The generator's last file-writing stage.")]
        public static int Write(string root, IEnumerable<RenderedType> rendered, bool cleanRedundant, Reporter reporter, ISet<string> cleanAssemblies = null,
            IDictionary<string, string> otherFiles = null)
        {
            List<RenderedType> types = rendered.ToList();
            Dictionary<string, string> fileTextByPath = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            Dictionary<string, string> typeByPath = new Dictionary<string, string>(StringComparer.OrdinalIgnoreCase);
            List<string> clashes = new List<string>();
            foreach (RenderedType type in types)
            {
                string relativePath = type.Ref.RelativePath + ".py";
                if (fileTextByPath.ContainsKey(relativePath))
                {
                    clashes.Add($"{typeByPath[relativePath]} and {type.Model.ClrName} would both be written to {relativePath}");
                    continue;
                }

                fileTextByPath[relativePath] = type.Text;
                typeByPath[relativePath] = type.Model.ClrName;
            }

            foreach (KeyValuePair<string, string> file in otherFiles ?? new Dictionary<string, string>())
                fileTextByPath[file.Key] = file.Value;

            //File names ignore upper and lower case on Windows, so one of the two classes would silently be lost
            if (clashes.Count > 0)
                throw new InvalidOperationException("Two classes would be written to the same file:" + Environment.NewLine + string.Join(Environment.NewLine, clashes));

            if (cleanRedundant)
            {
                HashSet<string> written = new HashSet<string>(types.Select(t => t.Ref.Assembly).Where(a => cleanAssemblies == null || cleanAssemblies.Contains(a)),
                    StringComparer.OrdinalIgnoreCase);

                CleanStaleClasses(root, fileTextByPath, written);
            }

            int count = 0;
            foreach (KeyValuePair<string, string> file in fileTextByPath.OrderBy(f => f.Key, StringComparer.Ordinal))
            {
                string path = Path.Combine(root, file.Key.Replace('/', Path.DirectorySeparatorChar));
                Directory.CreateDirectory(Path.GetDirectoryName(path));
                string text = file.Value.Replace("\r\n", "\n");

                if (File.Exists(path) && File.ReadAllText(path, m_Utf8) == text)
                    continue;

                File.WriteAllText(path, text, m_Utf8);
                count++;
            }

            return count;
        }

        /***************************************************/

        [Description("Lists the assemblies of the type index that this run did not generate: those with a module in bhom_schema/_index but no rendered type. With "
            + "repos (a run for some repositories) only the assemblies whose REPO is one of them count, so the assemblies of other repositories are left alone. "
            + "Generator calls it after a full run, so a failed build of an assembly is noticed instead of leaving its old classes behind.")]
        public static List<string> MissingAssemblies(string root, IEnumerable<RenderedType> rendered, IEnumerable<string> repos)
        {
            HashSet<string> generated = new HashSet<string>(rendered.Select(r => r.Ref.Assembly), StringComparer.OrdinalIgnoreCase);
            List<string> missing = new List<string>();
            string index = Path.Combine(root, IndexWriter.Folder.Replace('/', Path.DirectorySeparatorChar));
            if (!Directory.Exists(index))
                return missing;

            foreach (string file in Directory.GetFiles(index, "*.py").OrderBy(f => f, StringComparer.Ordinal))
            {
                string assembly = Path.GetFileNameWithoutExtension(file);
                if (assembly.StartsWith("_") || generated.Contains(assembly))
                    continue;

                if (repos != null && !repos.Contains(IndexWriter.Repo(File.ReadAllText(file, m_Utf8)) ?? "", StringComparer.OrdinalIgnoreCase))
                    continue;

                missing.Add(assembly);
            }

            return missing;
        }

        /***************************************************/

        [Description("Deletes an assembly that this run did not generate: the class files its type index module lists, "
            + "the folders left empty, and the module. Returns the number of files deleted. Generator calls it with --clean-missing-assemblies.")]
        public static int DeleteAssembly(string root, string assembly)
        {
            string module = Path.Combine(root, IndexWriter.Folder.Replace('/', Path.DirectorySeparatorChar), assembly + ".py");
            if (!File.Exists(module))
                return 0;

            int count = 0;
            foreach (string clrName in IndexWriter.TypeNames(File.ReadAllText(module, m_Utf8)))
            {
                string path = Path.Combine(root, ClassPath(clrName).Replace('/', Path.DirectorySeparatorChar));
                if (File.Exists(path))
                {
                    File.Delete(path);
                    count++;
                }
            }

            File.Delete(module);
            RemoveEmptyDirectories(Path.Combine(root, TypeRegistry.NamespacePackage));
            return count + 1;
        }

        /***************************************************/

        [Description("Returns the file of a class, relative to the output root, from its C# name: BH.oM.Base.BHoMGroup`1 is BH/oM/Base/BHoMGroup_1.py.")]
        public static string ClassPath(string clrName)
        {
            return clrName.Replace('`', '_').Replace('.', '/') + ".py";
        }

        /***************************************************/

        [Description("Returns the C# name of a class file under the output root, the inverse of ClassPath.")]
        public static string ClrNameOf(string relativePath)
        {
            string name = relativePath.Substring(0, relativePath.Length - 3).Replace('/', '.');
            return m_GenericSuffix.Replace(name, "`$1");
        }

        /***************************************************/

        [Description("Deletes the generated class files under BH that this run did not write and that belong to one of the written assemblies, then the folders left "
            + "empty. A class file is generated when the type index as it was before the run lists it, and that listing gives its assembly; a file the index does "
            + "not list is hand-written and stays. Write calls it when stale classes must be cleaned.")]
        private static void CleanStaleClasses(string root, Dictionary<string, string> fileTextByPath, HashSet<string> written)
        {
            string folder = Path.Combine(root, TypeRegistry.NamespacePackage);
            if (!Directory.Exists(folder))
                return;

            Dictionary<string, string> assemblyByType = IndexWriter.AssemblyByType(Path.Combine(root, IndexWriter.Folder.Replace('/', Path.DirectorySeparatorChar)));
            foreach (string file in Directory.EnumerateFiles(folder, "*.py", SearchOption.AllDirectories).ToList())
            {
                string relative = Path.GetRelativePath(root, file).Replace('\\', '/');
                if (fileTextByPath.ContainsKey(relative) || !assemblyByType.TryGetValue(ClrNameOf(relative), out string assembly))
                    continue;

                if (written.Contains(assembly))
                    File.Delete(file);
            }

            RemoveEmptyDirectories(folder);
        }

        /***************************************************/

        [Description("Recursively deletes the empty folders under a folder, and the __pycache__ folders left in them. CleanStaleClasses and DeleteAssembly call it.")]
        private static void RemoveEmptyDirectories(string folder)
        {
            if (!Directory.Exists(folder))
                return;

            foreach (string dir in Directory.GetDirectories(folder))
            {
                RemoveEmptyDirectories(dir);
                string cache = Path.Combine(dir, "__pycache__");
                if (Directory.Exists(cache) && Directory.EnumerateFileSystemEntries(dir).All(e => e == cache))
                    Directory.Delete(cache, true);

                if (!Directory.EnumerateFileSystemEntries(dir).Any())
                    Directory.Delete(dir);
            }
        }

        /***************************************************/
    }
}
