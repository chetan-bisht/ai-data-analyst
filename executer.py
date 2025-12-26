import pandas as pd
import matplotlib.pyplot as plt
import io
import sys

def execute_generated_code(code, df):
    """
    Executes code and captures the figure BEFORE it gets cleared.
    """
    
    # 1. Clear any old plots from previous runs
    plt.close('all') 
    
    # 2. Setup the Capture Buffer
    output_buffer = io.StringIO()
    sys.stdout = output_buffer

    figure = None
    error = None
    
    # 3. Define a "Fake" plt.show that does nothing
    # This prevents the AI from clearing the plot before we catch it
    def custom_show():
        pass
    
    # 4. Setup Local Scope
    local_scope = {
        "df": df,
        "pd": pd,
        "plt": plt
    }
    
    try:
        # Hijack the show method in the local scope
        # (We don't overwrite the real plt.show globally, just for this execution)
        # However, since plt is a module, we wrap the execution to handle it.
        
        # ACTUALLY, the easiest way is to modify the code string itself.
        # If the AI wrote "plt.show()", we remove it or comment it out.
        # But let's try the safer way: overriding it in execution.
        
        # We execute the code. 
        # Crucial: We map 'plt.show' to our 'custom_show' inside the exec environment? 
        # No, exec shares the module state. 
        # Better Strategy: We rely on plt.gcf() existing even if show() isn't called.
        
        # Let's simple "Monkey Patch" plt.show temporarily
        original_show = plt.show
        plt.show = custom_show # Disable showing
        
        exec(code, {}, local_scope)
        
        # restore original show immediately
        plt.show = original_show
        
        # 5. Check if a figure exists
        if plt.get_fignums():
            figure = plt.gcf() # Get Current Figure
            
    except Exception as e:
        error = str(e)
        # Restore show if it crashed
        plt.show = plt.show 
        
    finally:
        sys.stdout = sys.__stdout__

    text_output = output_buffer.getvalue()
    
    return text_output, figure, error