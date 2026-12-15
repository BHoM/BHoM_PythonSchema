using PythonSchemaGeneration.Loading;
using System.ComponentModel;

namespace PythonSchemaGeneration.Mapping
{
    //The set of C# types that get a Python class, and where each one lives
    public class TypeRegistry
    {
        /***************************************************/

        public const string RootPackage = "bhom_schema";
        public const string NamespacePackage = "BH";
        private readonly HashSet<Type> m_Types = new HashSet<Type>();
        private readonly Dictionary<Type, PyRef> m_Refs = new Dictionary<Type, PyRef>();

        /***************************************************/

        public IEnumerable<Type> Types { get { return m_Types; } }

        /***************************************************/

        [Description("Returns the generic type definition of a constructed generic type, or the type itself. Used wherever a generic type must be treated as one generated class.")]
        public static Type Definition(Type type)
        {
            return type.IsGenericType ? type.GetGenericTypeDefinition() : type;
        }

        /***************************************************/

        [Description("Adds the definition of a type to the set of types that get a Python class. The Generator fills the registry with the selected types before extraction starts.")]
        public void Add(Type type) { m_Types.Add(Definition(type)); }

        /***************************************************/

        [Description("Tells whether the type, or its generic definition, gets a Python class. The extractor and type mapper use it to decide whether a type is a generated oM type.")]
        public bool Contains(Type type) { return m_Types.Contains(Definition(type)); }

        /***************************************************/

        [Description("Returns the Python name, relative path and module of the class generated for a type, cached per type: the folders of its C# namespace and its " +
            "Python name, so BH.oM.Structure.Elements.Bar is BH/oM/Structure/Elements/Bar.py and its module path is its C# name. Also gives the assembly, from the same " +
            "path layout as the JSON schema. Used by the mapper to write imports and by the output writer to place files.")]
        public PyRef Ref(Type type)
        {
            Type def = Definition(type);
            if (m_Refs.TryGetValue(def, out PyRef pyRef))
                return pyRef;

            List<string> segments = (def.Namespace ?? "").Split('.').ToList();
            segments.Add(Naming.TypeName(def));

            pyRef = new PyRef
            {
                Name = segments[segments.Count - 1],
                RelativePath = string.Join("/", segments),
                Module = string.Join(".", segments),
                Assembly = BHoMAdapter.RelativeTypePath(def).Split('/')[0],
            };

            m_Refs[def] = pyRef;
            return pyRef;
        }

        /***************************************************/
    }
}
