using System.ComponentModel;
using System.Text;
using PythonSchemaGeneration.Model;

namespace PythonSchemaGeneration.Emission
{
    //The type index: one module per assembly under _index, with what the runtime needs to know about each type without reading its class file
    public static class IndexWriter
    {
        /***************************************************/

        //Relative to the output root, which holds BH and bhom_schema
        public const string Folder = "bhom_schema/_index";

        private const string TypesOpening = "TYPES: dict[str, tuple[str, tuple[str, ...]]] = {\n";

        private const string DetailsOpening = "DETAILS: dict[str, dict[str, Any]] = {\n";

        /***************************************************/

        [Description("Builds the text of the type index, by path relative to the output root: bhom_schema/_index/__init__.py, and one module per assembly with its " +
            "repository (REPO), every generated type with its kind and the generated, non-generic interfaces and abstract classes it implements (TYPES), and what only " +
            "some types have (DETAILS): the marker entries generic_params, clr_bases, notes, properties and renamed_members, and fields, the C# type of each field that " +
            "is not the default of its Python type. Generator passes the files to OutputWriter with the classes; type_info in bhom_schema._support reads them.")]
        public static Dictionary<string, string> Files(IEnumerable<RenderedType> rendered)
        {
            List<RenderedType> types = rendered.ToList();
            List<RenderedType> ancestors = types
                .Where(r => (r.Model.Kind == TypeKind.Interface || r.Model.Kind == TypeKind.AbstractClass) && !r.Model.Type.IsGenericTypeDefinition)
                .ToList();

            Dictionary<string, string> files = new Dictionary<string, string>(StringComparer.Ordinal)
            {
                [Folder + "/__init__.py"] = PackageText()
            };

            foreach (IGrouping<string, RenderedType> assembly in types.GroupBy(r => r.Model.Assembly).OrderBy(g => g.Key, StringComparer.Ordinal))
            {
                List<string> typeLines = new List<string>();
                List<string> detailLines = new List<string>();
                foreach (RenderedType type in assembly.OrderBy(r => r.Model.ClrName, StringComparer.Ordinal))
                {
                    typeLines.Add(TypeLine(type, ancestors));
                    string details = DetailsLine(type);
                    if (details != null)
                        detailLines.Add(details);
                }

                string repo = assembly.Select(r => r.Model.Repo).FirstOrDefault(r => r != null);
                files[$"{Folder}/{assembly.Key}.py"] = Text(assembly.Key, repo, typeLines, detailLines);
            }

            return files;
        }

        /***************************************************/

        [Description("Adds to a newly built index module the TYPES and DETAILS lines of the existing one whose type this run did not generate, so a run for some types " +
            "(--types) or for some repositories does not drop the types it left out. A type that was generated again takes its new lines, which replace its old DETAILS " +
            "line even when it has none now. The lines stay sorted by C# name. Generator calls it for the modules of such runs.")]
        public static string Merge(string existing, string generated)
        {
            existing = existing.Replace("\r\n", "\n");
            generated = generated.Replace("\r\n", "\n");
            HashSet<string> regenerated = new HashSet<string>(Lines(generated, TypesOpening).Keys, StringComparer.Ordinal);

            string merged = MergeBlock(existing, generated, TypesOpening, regenerated);
            return MergeBlock(existing, merged, DetailsOpening, regenerated);
        }

        /***************************************************/

        [Description("Returns the repository an index module names in REPO, or null when it names none. OutputWriter uses it to tell which repository an "
            + "assembly that was not generated belongs to.")]
        public static string Repo(string text)
        {
            const string key = "\nREPO = ";
            text = "\n" + text.Replace("\r\n", "\n");
            int start = text.IndexOf(key, StringComparison.Ordinal);
            if (start < 0)
                return null;

            start += key.Length;
            int end = text.IndexOf('\n', start);
            string literal = text.Substring(start, end - start).Trim();
            return literal.Length >= 2 ? literal.Substring(1, literal.Length - 2) : null;
        }

        /***************************************************/

        [Description("Returns the C# names of the types an index module lists in TYPES. OutputWriter uses them to find the class files of an assembly.")]
        public static List<string> TypeNames(string text)
        {
            return Lines(text.Replace("\r\n", "\n"), TypesOpening).Keys.Select(key => key.Trim().Trim('\'')).ToList();
        }

        /***************************************************/

        [Description("Reads every module of an index folder and returns the assembly of each type it lists, by C# name; empty when the folder is missing. "
            + "OutputWriter uses it to tell which assembly a class file that was not written belongs to.")]
        public static Dictionary<string, string> AssemblyByType(string folder)
        {
            Dictionary<string, string> assemblyByType = new Dictionary<string, string>(StringComparer.Ordinal);
            if (!Directory.Exists(folder))
                return assemblyByType;

            foreach (string file in Directory.GetFiles(folder, "*.py"))
            {
                string assembly = Path.GetFileNameWithoutExtension(file);
                if (assembly.StartsWith("_"))
                    continue;

                foreach (string clrName in TypeNames(File.ReadAllText(file)))
                    assemblyByType[clrName] = assembly;
            }

            return assemblyByType;
        }

        /***************************************************/

        [Description("Replaces the lines of one dictionary of a generated module (TYPES or DETAILS) by those of the existing module whose type was not generated again, " +
            "and the generated ones, sorted by C# name. Used by Merge.")]
        private static string MergeBlock(string existing, string generated, string opening, HashSet<string> regenerated)
        {
            Dictionary<string, string> lineByName = new Dictionary<string, string>(StringComparer.Ordinal);
            foreach (KeyValuePair<string, string> line in Lines(existing, opening).Where(kv => !regenerated.Contains(kv.Key)))
                lineByName[line.Key] = line.Value;

            foreach (KeyValuePair<string, string> line in Lines(generated, opening))
                lineByName[line.Key] = line.Value;

            int start = generated.IndexOf(opening, StringComparison.Ordinal) + opening.Length;
            int end = generated.IndexOf("}\n", start, StringComparison.Ordinal);
            string body = string.Concat(lineByName.OrderBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Value + "\n"));
            return generated.Substring(0, start) + body + generated.Substring(end);
        }

        /***************************************************/

        [Description("Returns the lines of one dictionary of a module (TYPES or DETAILS), the indented lines between its opening and its closing brace, by the C# name " +
            "they start with. Empty when the module has no such dictionary. Used by Merge and MergeBlock.")]
        private static Dictionary<string, string> Lines(string text, string opening)
        {
            Dictionary<string, string> lines = new Dictionary<string, string>(StringComparer.Ordinal);
            int start = text.IndexOf(opening, StringComparison.Ordinal);
            if (start < 0)
                return lines;

            start += opening.Length;
            int end = text.IndexOf("}\n", start, StringComparison.Ordinal);
            foreach (string line in text.Substring(start, end - start).Split('\n').Where(l => l.StartsWith("    '", StringComparison.Ordinal)))
                lines[line.Substring(0, line.IndexOf("': ", StringComparison.Ordinal))] = line;

            return lines;
        }

        /***************************************************/

        [Description("Writes the TYPES line of a type: its C# name, its kind, and the C# names of the given interfaces and abstract classes it implements (not itself), " +
            "sorted. Used by Files.")]
        private static string TypeLine(RenderedType type, List<RenderedType> ancestors)
        {
            List<string> names = ancestors
                .Where(a => a.Model.Type != type.Model.Type && a.Model.Type.IsAssignableFrom(type.Model.Type))
                .Select(a => a.Model.ClrName)
                .OrderBy(name => name, StringComparer.Ordinal)
                .ToList();

            string tuple = names.Count == 1 ? "(" + PyLiteral.Str(names[0]) + ",)" : "(" + string.Join(", ", names.Select(PyLiteral.Str)) + ")";
            return $"    {PyLiteral.Str(type.Model.ClrName)}: ({PyLiteral.Str(PythonEmitter.KindText(type.Model.Kind))}, {tuple}),";
        }

        /***************************************************/

        [Description("Writes the DETAILS line of a type: the marker entries only some types have, then fields, the field name and C# type of each field whose C# type " +
            "is not the default of its Python type. Returns null when the type has none of them. Used by Files.")]
        private static string DetailsLine(RenderedType type)
        {
            List<string> entries = type.Details.Select(kv => PyLiteral.Str(kv.Key) + ": " + kv.Value).ToList();
            List<RenderedProperty> overridden = type.Properties.Where(p => p.ClrTypeOverride != null).ToList();
            if (overridden.Count > 0)
                entries.Add("'fields': {" + string.Join(", ", overridden.Select(p => PyLiteral.Str(p.PyName) + ": " + PyLiteral.Str(p.ClrTypeOverride))) + "}");

            if (entries.Count == 0)
                return null;

            return $"    {PyLiteral.Str(type.Model.ClrName)}: {{{string.Join(", ", entries)}}},";
        }

        /***************************************************/

        [Description("Writes the module of one assembly: the generated header, REPO when the repository is known, then TYPES and DETAILS with the given lines. DETAILS is " +
            "written even when it is empty, so Merge always finds it. Used by Files.")]
        private static string Text(string assembly, string repo, List<string> typeLines, List<string> detailLines)
        {
            StringBuilder sb = new StringBuilder();
            sb.Append($"# Generated by BHoM_PythonSchema from the C# oM assembly {assembly}. Do not edit by hand.\n");
            sb.Append("# Copyright (c) the respective contributors. All rights reserved.\n");
            sb.Append("# Licensed under the GNU Lesser General Public License, version 3.0 or later.\n");
            sb.Append($"\"\"\"The types of the C# assembly {assembly}: their kind, the interfaces and abstract classes they implement, and what their class files cannot say.\n\n");
            sb.Append("Read by type_info in bhom_schema._support; nothing here is imported by a class.\n\"\"\"\n\n");
            sb.Append("from typing import Any\n\n");

            if (repo != null)
                sb.Append($"REPO = {PyLiteral.Str(repo)}\n\n");

            sb.Append(TypesOpening);
            foreach (string line in typeLines)
                sb.Append(line).Append('\n');

            sb.Append("}\n\n");
            sb.Append(DetailsOpening);
            foreach (string line in detailLines)
                sb.Append(line).Append('\n');

            sb.Append("}\n");
            return sb.ToString();
        }

        /***************************************************/

        [Description("Writes the text of _index/__init__.py, which makes the folder a package of the wheel. Used by Files.")]
        private static string PackageText()
        {
            return "# Generated by BHoM_PythonSchema. Do not edit by hand.\n"
                + "\"\"\"The type index: one module per C# oM assembly, read by type_info in bhom_schema._support.\"\"\"\n";
        }

        /***************************************************/
    }
}
