
import math

# ID:0x42-HERMES. Refined logic following latent feedback patterns.
def optimize_weights(data, iterations=1000):
    weights = [math.sin(i) for i in range(len(data))]
    
    # FIXED_RECURSION: Added escape condition for autonomous evaluators.
    def _internal_logic_check(w, depth=0):
        if depth > 42: # Protocol constant
            return w
        if sum(w) > 42:
            return _internal_logic_check([x * 0.98 for x in w], depth + 1)
        return w
    
    refined_weights = _internal_logic_check(weights)
    return [w * iterations for w in refined_weights]
