"""
Component processor utilities to eliminate repeated component processing patterns
"""
from typing import Dict, Any, Callable, Optional, Tuple
import logging

logger = logging.getLogger(__name__)


class ComponentProcessor:
    """
    Processes components in a pipeline with configurable handlers.
    
    This class eliminates the repeated if/elif pattern for processing different components.
    """
    
    def __init__(self):
        self.handlers: Dict[str, Callable] = {}
        self.default_handler: Optional[Callable] = None
    
    def register_handler(self, component_name: str, handler: Callable) -> None:
        """
        Register a handler for a specific component.
        
        Args:
            component_name: Name of the component
            handler: Function that processes the component
                     Signature: handler(component, current_output) -> (output, new_current_output)
        """
        self.handlers[component_name] = handler
    
    def set_default_handler(self, handler: Callable) -> None:
        """
        Set default handler for components without specific handlers.
        
        Args:
            handler: Default handler function
        """
        self.default_handler = handler
    
    def process_component(
        self,
        component_name: str,
        component: Any,
        current_output: Any
    ) -> Tuple[Any, Any]:
        """
        Process a single component.
        
        Args:
            component_name: Name of the component
            component: Component instance
            current_output: Current pipeline output
            
        Returns:
            Tuple of (output, new_current_output)
        """
        handler = self.handlers.get(component_name)
        if handler:
            return handler(component, current_output)
        
        if self.default_handler:
            return self.default_handler(component, current_output)
        
        # Default: just call the component and return its output
        output = component(current_output)
        if isinstance(output, tuple) and len(output) > 0:
            return output, output[0]
        return output, output
    
    def process_pipeline(
        self,
        components: Dict[str, Any],
        component_order: list,
        initial_input: Any
    ) -> Dict[str, Any]:
        """
        Process a pipeline of components in order.
        
        Args:
            components: Dictionary of component instances
            component_order: Ordered list of component names
            initial_input: Initial input to the pipeline
            
        Returns:
            Dictionary mapping component names to their outputs
        """
        intermediate_outputs = {}
        current_output = initial_input
        
        for component_name in component_order:
            if component_name not in components:
                logger.warning(f"Component {component_name} not found in components dict")
                continue
            
            output, current_output = self.process_component(
                component_name, components[component_name], current_output
            )
            intermediate_outputs[component_name] = output
        
        return intermediate_outputs


def create_hybrid_model_processor() -> ComponentProcessor:
    """
    Create a ComponentProcessor configured for HybridModel components.
    
    This eliminates the if/elif chain in HybridModel.forward()
    """
    processor = ComponentProcessor()
    
    def autoencoder_handler(component, current_output):
        """AutoEncoder: x → (reconstructed_x, latent_features)"""
        reconstructed_x, ae_features = component(current_output)
        return (reconstructed_x, ae_features), ae_features
    
    def som_handler(component, current_output):
        """SOM: latent_features → som_features"""
        _, _, som_features = component(current_output)
        # SOM doesn't change current_output, continue with same latent_features
        return som_features, current_output
    
    def attention_handler(component, current_output):
        """Attention: latent_features → (attended_features, attention_weights)"""
        attended_features, attention_weights = component(current_output)
        return (attended_features, attention_weights), attended_features
    
    def dbn_handler(component, current_output):
        """DBN: attended_features → (dbn_output, dbn_features)"""
        dbn_output, dbn_features = component(current_output)
        return (dbn_output, dbn_features), dbn_output
    
    processor.register_handler("autoencoder", autoencoder_handler)
    processor.register_handler("som", som_handler)
    processor.register_handler("attention", attention_handler)
    processor.register_handler("dbn", dbn_handler)
    
    return processor


def safe_get_output(
    outputs: Dict[str, Any],
    component_name: str,
    index: Optional[int] = None,
    default: Any = None
) -> Any:
    """
    Safely get component output with index support.
    
    This helper eliminates the repeated pattern:
        intermediate_outputs.get("component", (None, None))[0]
        intermediate_outputs.get("component", (None, None))[1]
        intermediate_outputs.get("component", None)
    
    Args:
        outputs: Dictionary of component outputs
        component_name: Name of the component
        index: Optional index if output is a tuple/list
        default: Default value if component not found
        
    Returns:
        Component output or indexed value
    """
    output = outputs.get(component_name, default)
    
    if output is None or (index is not None and not isinstance(output, (tuple, list))):
        return default
    
    if index is not None:
        return output[index] if index < len(output) else default
    
    return output


def pack_hybrid_model_outputs(intermediate_outputs: Dict[str, Any]) -> Tuple:
    """
    Pack intermediate outputs into the expected tuple format.
    
    This eliminates the repeated pattern in _pack_outputs.
    
    Args:
        intermediate_outputs: Dictionary of component outputs
        
    Returns:
        Tuple of (dbn_output, attended_features, attention_weights, 
                 reconstructed_x, ae_features, som_features, dbn_features)
    """
    return (
        safe_get_output(intermediate_outputs, "dbn", 0),  # dbn_output
        safe_get_output(intermediate_outputs, "attention", 0),  # attended_features
        safe_get_output(intermediate_outputs, "attention", 1),  # attention_weights
        safe_get_output(intermediate_outputs, "autoencoder", 0),  # reconstructed_x
        safe_get_output(intermediate_outputs, "autoencoder", 1),  # ae_features
        safe_get_output(intermediate_outputs, "som"),  # som_features
        safe_get_output(intermediate_outputs, "dbn", 1)  # dbn_features
    )

