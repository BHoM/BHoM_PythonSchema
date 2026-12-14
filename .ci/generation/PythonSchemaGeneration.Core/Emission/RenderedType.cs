using PythonSchemaGeneration.Mapping;
using PythonSchemaGeneration.Model;

namespace PythonSchemaGeneration.Emission
{
    public class RenderedType
    {
        public TypeModel Model;
        public PyRef Ref;
        public string Text;
        public HashSet<Type> References;          //imported by the module, used to find import cycles
        public HashSet<Type> ClosureReferences;   //everything that has to be generated too
        public List<RenderedProperty> Properties = new List<RenderedProperty>();
        public Dictionary<string, string> RenamedMembers = new Dictionary<string, string>();
        //The marker entries only some types have (generic_params, clr_bases, notes, properties, renamed_members), as Python literals, for the type index
        public List<KeyValuePair<string, string>> Details = new List<KeyValuePair<string, string>>();
    }
}
