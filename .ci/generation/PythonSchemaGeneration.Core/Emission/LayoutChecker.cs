using System.ComponentModel;
using PythonSchemaGeneration.Mapping;

namespace PythonSchemaGeneration.Emission
{
    //The rules that let a class be found from its C# name: one folder per namespace, one file per class
    public static class LayoutChecker
    {
        /***************************************************/

        [Description("Lists what stops the rendered types from being laid out by namespace: a namespace whose types come from more than one assembly, two types " +
            "with the same C# name, two files whose paths differ only in case, a class file next to a folder of the same name, and a namespace part that is not " +
            "a Python name or is a keyword. Generator fails the run when the list is not empty, since any of these would lose or misname a class.")]
        public static List<string> Problems(IEnumerable<RenderedType> rendered)
        {
            List<RenderedType> types = rendered.OrderBy(r => r.Model.ClrName, StringComparer.Ordinal).ToList();
            List<string> problems = new List<string>();

            foreach (IGrouping<string, RenderedType> group in types.GroupBy(r => r.Model.Namespace ?? ""))
            {
                List<string> assemblies = group.Select(r => r.Ref.Assembly).Distinct(StringComparer.Ordinal).OrderBy(a => a, StringComparer.Ordinal).ToList();
                if (assemblies.Count > 1)
                    problems.Add($"the namespace {group.Key} has types from more than one assembly ({string.Join(", ", assemblies)})");
            }

            foreach (IGrouping<string, RenderedType> group in types.GroupBy(r => r.Model.ClrName).Where(g => g.Count() > 1))
                problems.Add($"{group.Key} is the C# name of more than one type");

            foreach (IGrouping<string, RenderedType> group in types.GroupBy(r => r.Ref.RelativePath, StringComparer.OrdinalIgnoreCase).Where(g => g.Select(r => r.Ref.RelativePath).Distinct().Count() > 1))
                problems.Add($"{string.Join(" and ", group.Select(r => r.Model.ClrName))} would be written to files whose names differ only in case");

            HashSet<string> folders = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
            foreach (RenderedType type in types)
            {
                string[] parts = type.Ref.RelativePath.Split('/');
                for (int i = 1; i < parts.Length; i++)
                    folders.Add(string.Join("/", parts.Take(i)));
            }

            foreach (RenderedType type in types.Where(t => folders.Contains(t.Ref.RelativePath)))
                problems.Add($"{type.Model.ClrName} would be written next to a folder of the same name");

            foreach (string part in types.SelectMany(t => (t.Model.Namespace ?? "").Split('.')).Distinct(StringComparer.Ordinal).OrderBy(p => p, StringComparer.Ordinal))
            {
                //Naming.Identifier changes a keyword or a name with other characters
                if (Naming.Identifier(part) != part)
                    problems.Add($"the namespace part {part} is not a Python name, so its classes cannot be imported");
            }

            foreach (RenderedType type in types.Where(t => !(t.Model.Namespace ?? "").StartsWith(TypeRegistry.NamespacePackage + ".", StringComparison.Ordinal)))
                problems.Add($"the namespace of {type.Model.ClrName} does not start with {TypeRegistry.NamespacePackage}.");

            return problems;
        }

        /***************************************************/
    }
}
