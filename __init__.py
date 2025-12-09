from .nodes_dynamic_python_script import DynamicPythonScriptCompile, DynamicPythonScriptExecute, DynamicPythonScriptAddArgs, DynamicPythonScriptAddKwargs, DynamicPythonScriptAddMultipleArgs, DynamicPythonScriptGetResultLength, DynamicPythonScriptGetResult, DynamicPythonScriptListToPlain

NODE_CLASS_MAPPINGS = {
  "DynamicPythonScriptCompile": DynamicPythonScriptCompile,
  "DynamicPythonScriptExecute": DynamicPythonScriptExecute,
  "DynamicPythonScriptAddArgs": DynamicPythonScriptAddArgs,
  "DynamicPythonScriptAddKwargs": DynamicPythonScriptAddKwargs,
  "DynamicPythonScriptAddMultipleArgs": DynamicPythonScriptAddMultipleArgs,
  "DynamicPythonScriptGetResultLength": DynamicPythonScriptGetResultLength,
  "DynamicPythonScriptGetResult": DynamicPythonScriptGetResult,
  "DynamicPythonScriptListToPlain": DynamicPythonScriptListToPlain,
}
