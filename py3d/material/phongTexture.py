from py3d.material.phong import PhongMaterial 


class PhongTextureMaterial(PhongMaterial):
    def __init__(self,
                 texture=None,
                 property_dict=None,
                 number_of_light_sources=2,
                 bump_texture=None,
                 use_shadow=True):
        
        super().__init__(
            texture=texture,
            property_dict=None, 
            number_of_light_sources=number_of_light_sources,
            bump_texture=bump_texture,
            use_shadow=use_shadow
        )
        
        self.add_uniform("vec2", "repeatUV", [1.0, 1.0])
        self.add_uniform("vec2", "offsetUV", [0.0, 0.0])
        
        self.locate_uniforms() 
        self.set_properties(property_dict)
        
    
    @property
    def vertex_shader_code(self):
        
        original_code = super().vertex_shader_code
        
        uniforms_to_add = """
            uniform vec2 repeatUV;
            uniform vec2 offsetUV;
            """
            
        tiling_logic = """
                // ÁP DỤNG REPEAT VÀ OFFSET VÀO UV
                UV = vertexUV * repeatUV + offsetUV;
                """
        insertion_point_1 = "in vec3 vertexNormal;"
        replacement_point_2 = "UV = vertexUV;"
        if replacement_point_2 in original_code:
            modified_code = original_code.replace(replacement_point_2, tiling_logic.strip())
        else:
            modified_code = original_code.replace("UV = vertexUV;", tiling_logic.strip())
        modified_code = modified_code.replace(insertion_point_1, insertion_point_1 + uniforms_to_add)
        
        return modified_code
    pass
