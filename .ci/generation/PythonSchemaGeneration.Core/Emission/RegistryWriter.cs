using System.ComponentModel;
using System.Text;
using PythonSchemaGeneration.Model;

namespace PythonSchemaGeneration.Emission
{
    //The registry of an assembly folder: one line per class that JSON can name with _t, read by the Polymorphic type of interface fields
    public static class RegistryWriter
    {
        /***************************************************/

        public const string FileName = "_registry.py";

        /***************************************************/

        [Description("Builds the text of the _registry.py file of every assembly folder that holds a class JSON can name: for each concrete, non-generic class, its C# name, " +
            "its module path below bhom_schema, and the C# names of the generated, non-generic interfaces and abstract classes it implements. Polymorphic finds the " +
            "implementers of an interface from these lines, so an interface module does not list them. Returns the text by path relative to the package root; Generator " +
            "passes it to OutputWriter with the classes.")]
        public static Dictionary<string, string> Files(IEnumerable<RenderedType> rendered)
        {
            List<RenderedType> types = rendered.ToList();
            List<RenderedType> interfaces = types
                .Where(r => (r.Model.Kind == TypeKind.Interface || r.Model.Kind == TypeKind.AbstractClass) && !r.Model.Type.IsGenericTypeDefinition)
                .ToList();

            Dictionary<string, List<string>> linesByFolder = new Dictionary<string, List<string>>(StringComparer.Ordinal);
            foreach (RenderedType type in types.Where(r => IsNamedByJson(r.Model.Type)).OrderBy(r => r.Model.Type.FullName, StringComparer.Ordinal))
            {
                List<string> ancestors = interfaces
                    .Where(i => i.Model.Type.IsAssignableFrom(type.Model.Type))
                    .Select(i => i.Model.ClrName)
                    .OrderBy(name => name, StringComparer.Ordinal)
                    .ToList();

                string folder = type.Ref.RelativePath.Split('/')[0];
                if (!linesByFolder.ContainsKey(folder))
                    linesByFolder[folder] = new List<string>();

                string ancestorText = ancestors.Count == 1 ? "(" + PyLiteral.Str(ancestors[0]) + ",)" : "(" + string.Join(", ", ancestors.Select(PyLiteral.Str)) + ")";
                linesByFolder[folder].Add($"    {PyLiteral.Str(type.Model.Type.FullName)}: ({PyLiteral.Str(type.Ref.RelativePath.Replace('/', '.'))}, {ancestorText}),");
            }

            return linesByFolder.ToDictionary(kv => kv.Key + "/" + FileName, kv => Text(kv.Key, kv.Value));
        }

        /***************************************************/

        [Description("Adds to a newly built registry text the lines of the existing one whose class this run did not generate, so a run for some types (--types) " +
            "does not drop the classes it left out. The lines stay sorted by C# name. Generator calls it for the registries of such a run.")]
        public static string Merge(string existing, string generated)
        {
            Dictionary<string, string> lineByName = new Dictionary<string, string>(StringComparer.Ordinal);
            foreach (string line in ClassLines(existing).Concat(ClassLines(generated)))
                lineByName[line.Substring(0, line.IndexOf("': (", StringComparison.Ordinal))] = line;

            string opening = "= {\n";
            int start = generated.IndexOf(opening, StringComparison.Ordinal) + opening.Length;
            return generated.Substring(0, start) + string.Concat(lineByName.OrderBy(kv => kv.Key, StringComparer.Ordinal).Select(kv => kv.Value + "\n")) + "}\n";
        }

        /***************************************************/

        [Description("Says whether JSON can name a type with _t: a class or struct that is neither abstract, an enum nor generic. The same classes the interfaces used to " +
            "list. Used by Files.")]
        public static bool IsNamedByJson(Type type)
        {
            return !type.IsInterface && !type.IsAbstract && !type.IsEnum && !type.IsGenericType;
        }

        /***************************************************/

        [Description("Returns the class lines of a registry text, the indented lines between the braces of CLASSES. Used by Merge.")]
        private static IEnumerable<string> ClassLines(string text)
        {
            return text.Replace("\r\n", "\n").Split('\n').Where(line => line.StartsWith("    '", StringComparison.Ordinal) && line.Contains("': (", StringComparison.Ordinal));
        }

        /***************************************************/

        [Description("Writes the module text of one registry: the generated header, then the CLASSES dictionary with the given lines. Used by Files.")]
        private static string Text(string folder, List<string> lines)
        {
            StringBuilder sb = new StringBuilder();
            sb.Append($"# Generated by BHoM_PythonSchema from the C# oM assembly of the {folder} folder. Do not edit by hand.\n");
            sb.Append("# Copyright (c) the respective contributors. All rights reserved.\n");
            sb.Append("# Licensed under the GNU Lesser General Public License, version 3.0 or later.\n");
            sb.Append("\"\"\"The classes of this folder that JSON can name with _t: C# name to (module below bhom_schema, the interfaces and abstract classes it implements).\n\n");
            sb.Append("Interface fields (Polymorphic in bhom_schema._support) read it to find the class a _t value names, and import only that class.\n\"\"\"\n\n");
            sb.Append("CLASSES: dict[str, tuple[str, tuple[str, ...]]] = {\n");

            foreach (string line in lines)
                sb.Append(line).Append('\n');

            sb.Append("}\n");
            return sb.ToString();
        }

        /***************************************************/
    }
}
