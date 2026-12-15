using System.Reflection;

namespace PythonSchemaGeneration
{
    public class GenerationOptions
    {
        public string AssemblyFolder;                       //folder with the oM dlls (used when Assemblies is null)

        public List<Assembly> Assemblies;                   //already loaded assemblies, for tests

        public List<string> Organisations = new List<string> { "BHoM" };

        public string OutputFolder;                         //the folder that holds BH and bhom_schema (src), or the bhom_schema folder; null to render only

        public List<string> Repos;                          //Owner/Name of the repositories to convert (from the assembly descriptions); their dependencies are generated too. Null converts every loaded repository.

        public List<string> TypeFilter;                     //full names of root types; their dependencies are generated too. Null generates everything.

        public string ReleaseVersion;                       //Major.Minor of a release (for example 10.0): _version.py then holds the release version, and the run fails when it is not the version read

        public bool CleanMissingAssemblies;                 //delete the assembly folders of the package that a full run did not generate, instead of only listing them

        public string ManifestPath;

        public string ReportPath;
    }
}
