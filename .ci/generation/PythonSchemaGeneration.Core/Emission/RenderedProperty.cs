using PythonSchemaGeneration.Model;

namespace PythonSchemaGeneration.Emission
{
    public class RenderedProperty
    {
        public string Name;
        public string PyName;
        public string ClrType;
        //The C# type when it is not the default of the Python type, as the ClrType marker and the type index record it; null otherwise
        public string ClrTypeOverride;
        public string PyType;
        public bool HasDefault;
        public string Default;
        public string Description;
        public QuantityModel Quantity;
        public string DisplayText;
        public bool IsDynamic;
    }
}
