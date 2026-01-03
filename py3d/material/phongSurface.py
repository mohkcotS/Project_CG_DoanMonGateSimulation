from py3d.material.phong import PhongMaterial

class SurfaceMaterial(PhongMaterial):
    def __init__(self, *args, **kwargs):
        kwargs.setdefault("number_of_light_sources", 2)   # ambient + sun
        kwargs.setdefault("use_shadow", True)             # enable shadows
        super().__init__(*args, **kwargs)
