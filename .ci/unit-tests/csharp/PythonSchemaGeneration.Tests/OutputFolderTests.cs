using PythonSchemaGeneration.Emission;
using PythonSchemaGeneration.Mapping;
using PythonSchemaGeneration.Model;

namespace PythonSchemaGeneration.Tests
{
    //What the generator does about files and folders it cannot place, or no longer generates
    public class OutputFolderTests
    {
        private const string FixtureRepo = "BHoM/CSharpSchema_Test";

        /***************************************************/

        [Description("Builds a generated type with only the C# name and the output path, which is all the output writer reads. Used by the file name tests.")]
        private static RenderedType Rendered(string clrName, string relativePath)
        {
            return new RenderedType { Model = new TypeModel { ClrName = clrName }, Ref = new PyRef { RelativePath = relativePath }, Text = "x = 1\n" };
        }

        /***************************************************/

        [Description("Builds a generated type placed by its namespace, with the assembly it comes from. Used by the layout check tests.")]
        private static RenderedType Laid(string clrName, string assembly)
        {
            int dot = clrName.LastIndexOf('.');
            return new RenderedType
            {
                Model = new TypeModel { ClrName = clrName, Namespace = clrName.Substring(0, dot) },
                Ref = new PyRef { RelativePath = clrName.Replace('.', '/'), Module = clrName, Name = clrName.Substring(dot + 1), Assembly = assembly },
                Text = "x = 1\n"
            };
        }

        [Description("Writes a generated class of an assembly under the output root, and the module of the type index that lists it with its repository, as a " +
            "run that generated the assembly would. The missing assembly tests use it to make an assembly that the run will not generate.")]
        private static string WriteOldAssembly(string root, string assembly, string repo)
        {
            string namespaceName = "BH.oM." + assembly.Replace("_oM", "");
            string file = Path.Combine(root, "BH", "oM", assembly.Replace("_oM", ""), "Thing.py");
            Directory.CreateDirectory(Path.GetDirectoryName(file));
            File.WriteAllText(file, OutputWriter.GeneratedHeader + "\nclass Thing:\n    pass\n");

            string index = Path.Combine(root, "bhom_schema", "_index");
            Directory.CreateDirectory(index);
            File.WriteAllText(Path.Combine(index, assembly + ".py"), $"{OutputWriter.GeneratedHeader}\nREPO = '{repo}'\n\nTYPES: dict[str, tuple[str, tuple[str, ...]]] = {{\n    '{namespaceName}.Thing': ('class', ()),\n}}\n");
            return file;
        }

        /***************************************************/

        [Description("Runs the generator over the fixtures and BHoM for the fixture repository into a package folder, with the clean-up option as asked. The missing " +
            "folder tests use it.")]
        private static GenerationResult Run(string package, bool clean)
        {
            return Generator.Run(new GenerationOptions
            {
                Assemblies = new List<System.Reflection.Assembly> { FixtureOutput.Alpha, FixtureOutput.Beta, typeof(BH.oM.Base.BHoMObject).Assembly },
                Repos = new List<string> { FixtureRepo },
                OutputFolder = package,
                CleanMissingAssemblies = clean,
            });
        }

        /***************************************************/

        [Test]
        [Description("Checks that two classes whose file names differ only in upper and lower case stop the run with an error that names both, and write nothing. " +
            "Protects the package from silently losing one of two classes on Windows.")]
        public void ClassesWithTheSameFileNameStopTheRun()
        {
            string folder = Path.Combine(Path.GetTempPath(), "pysg-clash-" + Guid.NewGuid().ToString("N"));
            try
            {
                RenderedType[] clashing = { Rendered("BH.oM.Demo.Panel", "BH/oM/Demo/Panel"), Rendered("BH.oM.Demo.PANEL", "BH/oM/Demo/PANEL") };
                InvalidOperationException error = Assert.Throws<InvalidOperationException>(() => OutputWriter.Write(folder, clashing, true, new PythonSchemaGeneration.Reporting.Reporter()));

                Assert.That(error.Message, Does.Contain("BH.oM.Demo.Panel").And.Contain("BH.oM.Demo.PANEL"));
                Assert.That(Directory.Exists(folder), Is.False);
            }
            finally
            {
                if (Directory.Exists(folder)) Directory.Delete(folder, true);
            }
        }

        /***************************************************/

        [Test]
        [Description("Checks that the layout checks name a namespace shared by two assemblies, a case-only clash, a class next to a folder of the same name and " +
            "a keyword namespace part, and accept the fixtures. Protects the rule that a class is found from its C# name alone.")]
        public void TheLayoutChecksFindEveryClash()
        {
            RenderedType[] clashing =
            {
                Laid("BH.oM.Demo.Panel", "Demo_oM"),
                Laid("BH.oM.Demo.Opening", "Other_oM"),
                Laid("BH.oM.Demo.PANEL", "Demo_oM"),
                Laid("BH.oM.Demo.Elements", "Demo_oM"),
                Laid("BH.oM.Demo.Elements.Bar", "Demo_oM"),
                Laid("BH.oM.Demo.class.Beam", "Demo_oM"),
            };

            string problems = string.Join("\n", LayoutChecker.Problems(clashing));

            Assert.That(problems, Does.Contain("the namespace BH.oM.Demo has types from more than one assembly (Demo_oM, Other_oM)"));
            Assert.That(problems, Does.Contain("differ only in case"));
            Assert.That(problems, Does.Contain("BH.oM.Demo.Elements would be written next to a folder of the same name"));
            Assert.That(problems, Does.Contain("the namespace part class is not a Python name"));
            Assert.That(LayoutChecker.Problems(FixtureOutput.Result.Types), Is.Empty);
        }

        /***************************************************/

        [Test]
        [Description("Checks that a full run for a repository warns about an assembly of that repository in the type index that it did not generate and keeps its " +
            "files, while an assembly of another repository is neither listed nor touched. Protects the weekly run from hiding an assembly whose build failed.")]
        public void AnAssemblyThatWasNotGeneratedIsListed()
        {
            string folder = Path.Combine(Path.GetTempPath(), "pysg-missing-" + Guid.NewGuid().ToString("N"));
            try
            {
                string old = WriteOldAssembly(folder, "Old_oM", FixtureRepo);
                string other = WriteOldAssembly(folder, "Other_oM", "BHoM/Other");

                GenerationResult result = Run(folder, false);

                Assert.That(result.Reporter.Warnings, Has.Some.Contain("Old_oM").And.Some.Contain("--clean-missing-assemblies"));
                Assert.That(result.Reporter.Warnings, Has.None.Contain("Other_oM"));
                Assert.That(File.Exists(old), Is.True);
                Assert.That(File.Exists(other), Is.True);
            }
            finally
            {
                if (Directory.Exists(folder)) Directory.Delete(folder, true);
            }
        }

        /***************************************************/

        [Test]
        [Description("Checks that --clean-missing-assemblies deletes the classes and index module of a missing assembly of the requested repository and nothing " +
            "else. Protects the option from removing the classes of other repositories or the support package.")]
        public void TheCleanOptionDeletesOnlyTheMissingAssembliesOfTheRepository()
        {
            string folder = Path.Combine(Path.GetTempPath(), "pysg-clean-missing-" + Guid.NewGuid().ToString("N"));
            try
            {
                string old = WriteOldAssembly(folder, "Old_oM", FixtureRepo);
                string other = WriteOldAssembly(folder, "Other_oM", "BHoM/Other");
                Directory.CreateDirectory(Path.Combine(folder, "bhom_schema", "_support"));

                GenerationResult result = Run(folder, true);

                Assert.That(File.Exists(old), Is.False);
                Assert.That(Directory.Exists(Path.GetDirectoryName(old)), Is.False, "the folder left empty goes too");
                Assert.That(File.Exists(Path.Combine(folder, "bhom_schema", "_index", "Old_oM.py")), Is.False);
                Assert.That(File.Exists(other), Is.True);
                Assert.That(File.Exists(Path.Combine(folder, "bhom_schema", "_index", "Other_oM.py")), Is.True);
                Assert.That(Directory.Exists(Path.Combine(folder, "bhom_schema", "_support")), Is.True);
                Assert.That(result.Reporter.Warnings, Has.None.Contain("Old_oM"));
            }
            finally
            {
                if (Directory.Exists(folder)) Directory.Delete(folder, true);
            }
        }

        /***************************************************/

        [Test]
        [Description("Checks that only the assembly folders left in bhom_schema from before the namespace layout are listed as old, never the hand-written tables, " +
            "mapping, support or type index folders. Protects them from the clean-up option, which deletes the folders that are listed.")]
        public void TheHandWrittenFoldersAreNeverOld()
        {
            string folder = Path.Combine(Path.GetTempPath(), "pysg-tables-" + Guid.NewGuid().ToString("N"));
            try
            {
                string package = Path.Combine(folder, "bhom_schema");
                foreach (string name in new[] { "tables", "mapping", "_support", "_index", "Structure_oM" })
                    Directory.CreateDirectory(Path.Combine(package, name));

                Assert.That(OutputWriter.OldAssemblyFolders(folder), Is.EqualTo(new[] { "Structure_oM" }));
            }
            finally
            {
                if (Directory.Exists(folder)) Directory.Delete(folder, true);
            }
        }

        /***************************************************/

        [Test]
        [Description("Checks that a run for some types only does not list or delete assemblies. Protects partial runs, which never say what the whole package is.")]
        public void APartialRunNeverListsMissingAssemblies()
        {
            string folder = Path.Combine(Path.GetTempPath(), "pysg-partial-missing-" + Guid.NewGuid().ToString("N"));
            try
            {
                string old = WriteOldAssembly(folder, "Old_oM", FixtureRepo);

                GenerationResult result = Generator.Run(new GenerationOptions
                {
                    Assemblies = new List<System.Reflection.Assembly> { FixtureOutput.Alpha, FixtureOutput.Beta, typeof(BH.oM.Base.BHoMObject).Assembly },
                    TypeFilter = new List<string> { "BH.oM.FixtureAlpha.Beam" },
                    OutputFolder = folder,
                    CleanMissingAssemblies = true,
                });

                Assert.That(File.Exists(old), Is.True);
                Assert.That(result.Reporter.Warnings, Has.None.Contain("Old_oM"));
            }
            finally
            {
                if (Directory.Exists(folder)) Directory.Delete(folder, true);
            }
        }
    }
}
