using PythonSchemaGeneration;
using PythonSchemaGeneration.Reporting;

//Exit codes: 0 done (types that cannot be converted are skipped), 1 a warning kind is not in the baseline or the release version does not match, 2 wrong command line
CommandLine command = CommandLine.Parse(args);
if (command.Error != null)
{
    Console.Error.WriteLine(command.Error);
    Console.Error.WriteLine(CommandLine.Usage);
    return 2;
}

GenerationResult result;
try
{
    result = Generator.Run(command.Options);
}
catch (InvalidOperationException e)
{
    Console.Error.WriteLine("error: " + e.Message);
    return 1;
}

Console.WriteLine($"Generated {result.Types.Count} of {result.AvailableTypes} types, wrote {result.FilesWritten} files, {result.Reporter.Warnings.Count} warnings.");

foreach (string warning in result.Reporter.Warnings.Take(25))
    Console.WriteLine("  warning: " + warning);

//A type that cannot be converted is skipped, with the types that use it, so the rest of the package is still written
int exitCode = 0;
foreach (string type in result.FailedTypes)
    Console.WriteLine($"skipped: {type} (see the report for the reason)");

if (result.FailedTypes.Count > 0)
    Console.WriteLine($"Skipped {result.FailedTypes.Count} types.");

if (command.WriteBaselinePath != null)
{
    WarningBaseline.Write(command.WriteBaselinePath, result.Reporter.Warnings);
    Console.WriteLine($"Wrote {WarningBaseline.Kinds(result.Reporter.Warnings).Count} warning kinds to {command.WriteBaselinePath}");
}

if (command.BaselinePath != null)
{
    (List<string> newKinds, List<string> goneKinds) = WarningBaseline.Compare(result.Reporter.Warnings, WarningBaseline.Read(command.BaselinePath));
    foreach (string kind in goneKinds)
        Console.WriteLine($"note: the warning kind '{kind}' no longer occurs; remove it from the baseline");

    foreach (string kind in newKinds)
    {
        Console.Error.WriteLine($"error: new warning kind not in the baseline: {kind}");
        exitCode = 1;
    }
}

return exitCode;
