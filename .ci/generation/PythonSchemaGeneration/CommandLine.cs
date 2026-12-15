using System.ComponentModel;

namespace PythonSchemaGeneration
{
    //The command line of the generator. Options that are not known are an error, so a misspelt one is not silently ignored.
    public class CommandLine
    {
        /***************************************************/

        private static readonly string[] m_Known = { "output", "assemblies", "org", "repos", "types", "manifest", "report", "baseline-warnings", "write-baseline", "release", "clean-missing-assemblies" };

        //Options that stand alone, without a value
        private static readonly string[] m_Flags = { "clean-missing-assemblies" };

        public const string Usage = "Usage: PythonSchemaGeneration --output <src folder, which holds BH and bhom_schema> [--assemblies <folder>] [--org BHoM,Other] [--repos BHoM/BHoM,BHoM/Other_Toolkit] "
            + "[--types A,B] [--manifest <file>] [--report <file>] [--baseline-warnings <file>] [--write-baseline <file>] [--release <Major.Minor>] [--clean-missing-assemblies]";

        public GenerationOptions Options { get; private set; }

        //Known warning kinds; a run with a kind that is not in this file fails
        public string BaselinePath { get; private set; }

        //Writes the kinds of this run's warnings to this file
        public string WriteBaselinePath { get; private set; }

        public string Error { get; private set; }

        /***************************************************/

        [Description("Parses the generator's command-line arguments into the generation options and the warning-baseline paths, or sets an error for an unknown option, a "
            + "missing value or a missing --output. The first stage of the generator's Program, which exits with code 2 on an error.")]
        public static CommandLine Parse(string[] args)
        {
            CommandLine result = new CommandLine();
            Dictionary<string, string> arguments = new Dictionary<string, string>();
            for (int i = 0; i < args.Length; i++)
            {
                if (!args[i].StartsWith("--"))
                    return result.Fail($"Unexpected argument '{args[i]}'.");

                string name = args[i].Substring(2);
                if (!m_Known.Contains(name))
                    return result.Fail($"Unknown option --{name}.");

                if (m_Flags.Contains(name))
                {
                    arguments[name] = "true";
                    continue;
                }

                if (i + 1 >= args.Length || args[i + 1].StartsWith("--"))
                    return result.Fail($"Option --{name} needs a value.");

                arguments[name] = args[++i];
            }

            if (!arguments.ContainsKey("output"))
                return result.Fail("Missing --output <path to the folder that holds BH and bhom_schema, such as src>.");

            result.Options = new GenerationOptions
            {
                OutputFolder = arguments["output"],
                ReportPath = arguments.GetValueOrDefault("report"),
                ManifestPath = arguments.GetValueOrDefault("manifest"),
                AssemblyFolder = arguments.GetValueOrDefault("assemblies"),
            };

            if (arguments.TryGetValue("org", out string orgs))
                result.Options.Organisations = Split(orgs);

            if (arguments.TryGetValue("repos", out string repos))
                result.Options.Repos = Split(repos);

            if (arguments.TryGetValue("types", out string types))
                result.Options.TypeFilter = Split(types);

            result.Options.ReleaseVersion = arguments.GetValueOrDefault("release");
            result.Options.CleanMissingAssemblies = arguments.ContainsKey("clean-missing-assemblies");
            result.BaselinePath = arguments.GetValueOrDefault("baseline-warnings");
            result.WriteBaselinePath = arguments.GetValueOrDefault("write-baseline");
            return result;
        }

        /***************************************************/

        [Description("Stores an error message and returns the command line so Parse can report a failure in one statement.")]
        private CommandLine Fail(string message)
        {
            Error = message;
            return this;
        }

        /***************************************************/

        [Description("Splits a comma-separated option value into trimmed, non-empty items. Used for --org, --repos and --types.")]
        private static List<string> Split(string text)
        {
            return text.Split(',', StringSplitOptions.RemoveEmptyEntries).Select(x => x.Trim()).ToList();
        }

        /***************************************************/
    }
}
