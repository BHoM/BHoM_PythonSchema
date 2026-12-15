namespace PythonSchemaGeneration.Mapping
{
    public class PyRef
    {
        public string RelativePath;   //BH/oM/Namespace/Folders/Name: the C# namespace as folders, forward slashes
        public string Module;         //BH.oM.Namespace.Folders.Name
        public string Name;           //Class name, identical to the last module segment
        public string Assembly;       //Name of the C# assembly, which tells apart imported classes of the same name
    }
}
