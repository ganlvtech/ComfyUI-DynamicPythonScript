from comfy.comfy_types import IO

class DynamicPythonScriptCompile:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "script": (IO.STRING, {"multiline": True, "default": "def main(arg0, key0=None):\n    return (f\"Hello, world! arg0={arg0:06d} key0={key0.upper()}\",)\n", "tooltip": "it should return a tuple of results"}),
                "seed": (IO.INT, {"default": 0, "min": 0, "max": 0xffffffffffffffff, "step": 1, "tooltip": "compiled_namespace is mutable. If you use global variables, state changes will be preserved. Change seed to reset."}),
            }
        }

    RETURN_TYPES = ("DYNAMIC_PYTHON_SCRIPT",)
    RETURN_NAMES = ("compiled_namespace",)
    FUNCTION = "execute"

    def execute(self, script: str, seed: int):
        namespace = {}
        exec(script, namespace)
        return (namespace,)


class DynamicPythonScriptExecute:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "compiled_namespace": ("DYNAMIC_PYTHON_SCRIPT",),
                "main_function": (IO.STRING, {"default": "main", "tooltip": "The name of the main function to call in the script."}),
                "raise_exception": (IO.BOOLEAN, {"default": True}),
                "seed": (IO.INT, {"default": 0, "min": 0, "max": 0xffffffffffffffff, "step": 1, "tooltip": "Change seed to reset ComfyUI cache for this node."}),
            },
            "optional": {
                "args": ("DYNAMIC_PYTHON_SCRIPT_ARGS",),
                "kwargs": ("DYNAMIC_PYTHON_SCRIPT_KWARGS",),
            }
        }

    RETURN_TYPES = ("DYNAMIC_PYTHON_SCRIPT_RESULTS", IO.STRING, IO.STRING)
    RETURN_NAMES = ("results", "error_message", "stack_trace")
    FUNCTION = "execute"

    def execute(self, compiled_namespace: dict, main_function: str, raise_exception: bool, seed: int, args=None, kwargs=None):
        if args is None:
            args = []
        if kwargs is None:
            kwargs = {}
        if main_function not in compiled_namespace:
            raise ValueError(f"No main function '{main_function}' found in script")
        if raise_exception:
            return (compiled_namespace[main_function](*args, **kwargs), "", "")
        else:
            try:
                return (compiled_namespace[main_function](*args, **kwargs), "", "")
            except Exception as e:
                return (None, str(e), str(e.__traceback__))


class DynamicPythonScriptAddArgs:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "arg": (IO.ANY,),
            },
            "optional": {
                "args": ("DYNAMIC_PYTHON_SCRIPT_ARGS",),
            }
        }

    RETURN_TYPES = ("DYNAMIC_PYTHON_SCRIPT_ARGS",)
    FUNCTION = "execute"

    def execute(self, arg, args=None):
        if args is None:
            args = []
        else:
            args = args.copy()
        args.append(arg)
        return (args,)


class DynamicPythonScriptAddKwargs:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "key": (IO.STRING, {"default": "key"}),
                "value": (IO.ANY,),
            },
            "optional": {
                "kwargs": ("DYNAMIC_PYTHON_SCRIPT_KWARGS",),
            }
        }

    RETURN_TYPES = ("DYNAMIC_PYTHON_SCRIPT_KWARGS",)
    FUNCTION = "execute"

    def execute(self, key: str, value: any, kwargs=None):
        if kwargs is None:
            kwargs = {}
        else:
            kwargs = kwargs.copy()
        kwargs[key] = value
        return (kwargs,)


class DynamicPythonScriptAddMultipleArgs:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "arg_count": ("INT", {"default": 1, "min": 0, "max": 5, "step": 1}),
                "kwarg_count": ("INT", {"default": 1, "min": 0, "max": 5, "step": 1}),
            },
            "optional": {
                "arg0": (IO.ANY,),
                "arg1": (IO.ANY,),
                "arg2": (IO.ANY,),
                "arg3": (IO.ANY,),
                "arg4": (IO.ANY,),
                "key0": (IO.STRING, {"default": "key0"}), "value0": (IO.ANY,),
                "key1": (IO.STRING, {"default": "key1"}), "value1": (IO.ANY,),
                "key2": (IO.STRING, {"default": "key2"}), "value2": (IO.ANY,),
                "key3": (IO.STRING, {"default": "key3"}), "value3": (IO.ANY,),
                "key4": (IO.STRING, {"default": "key4"}), "value4": (IO.ANY,),
                "args": ("DYNAMIC_PYTHON_SCRIPT_ARGS",),
                "kwargs": ("DYNAMIC_PYTHON_SCRIPT_KWARGS",),
            }
        }

    RETURN_TYPES = ("DYNAMIC_PYTHON_SCRIPT_ARGS", "DYNAMIC_PYTHON_SCRIPT_KWARGS",)
    FUNCTION = "execute"

    def execute(self, arg_count, kwarg_count, args=None, kwargs=None, **kwargs2):
        if args is None:
            args = []
        else:
            args = args.copy()
        if kwargs is None:
            kwargs = {}
        else:
            kwargs = kwargs.copy()
        for i in range(0, arg_count):
            args.append(kwargs2.get(f"arg{i}"))
        for i in range(0, kwarg_count):
            kwargs[kwargs2.get(f"key{i}")] = kwargs2.get(f"value{i}")
        return (args, kwargs,)


class DynamicPythonScriptGetResultLength:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "args": ("DYNAMIC_PYTHON_SCRIPT_RESULTS",),
            }
        }

    RETURN_TYPES = (IO.INT,)
    FUNCTION = "execute"

    def execute(self, args: list):
        return (len(args),)


class DynamicPythonScriptGetResult:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "index": ("INT", {"default": 0, "min": 0, "max": 100, "step": 1}),
                "args": ("DYNAMIC_PYTHON_SCRIPT_RESULTS",),
            }
        }

    RETURN_TYPES = (IO.ANY,)
    FUNCTION = "execute"

    def execute(self, index: int, args: list):
        if index < 0 or index >= len(args):
            raise IndexError(f"Index {index} out of range for args with length {len(args)}")
        return (args[index],)


class DynamicPythonScriptListToPlain:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "value": (IO.ANY,),
            }
        }

    INPUT_IS_LIST = True
    RETURN_TYPES = (IO.ANY,)
    FUNCTION = "execute"

    def execute(self, value: list):
        return (value,)
