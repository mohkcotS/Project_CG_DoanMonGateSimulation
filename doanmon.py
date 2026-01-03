#!/usr/bin/python3
import math
import random

from helper import ObjectHelper
from py3d.core.base import Base
from py3d.core.matrix import Matrix
from py3d.core_ext.camera import Camera
from py3d.core_ext.mesh import Mesh
from py3d.core_ext.renderer import Renderer
from py3d.core_ext.scene import Scene
from py3d.geometry.box import BoxGeometry
from py3d.geometry.cylindrical import CylindricalGeometry
from py3d.geometry.rectangle import RectangleGeometry
from py3d.geometry.sphere import SphereGeometry
from py3d.material.phongSurface import SurfaceMaterial
from py3d.material.phongTexture import PhongTextureMaterial
from py3d.material.surface import SurfaceMaterial as nsm
from py3d.material.texture import TextureMaterial
from py3d.extras.movement_rig import MovementRig
from py3d.light.ambient import AmbientLight
from py3d.light.directional import DirectionalLight
from py3d.core_ext.texture import Texture
from data import paths

class Example(Base):

    def add_visitor(self):
        self.visitors = []
        num_paths = len(self.all_paths)
        for i in range (40):
            v = self.helper.make_visitor()
            path_index = i % num_paths 
            selected_path = self.all_paths[path_index]
            start_index = random.randint(0, len(selected_path)-1)
            start_pos = selected_path[start_index]

            v.set_position(start_pos)
            self.scene.add(v)
            self.visitors.append({
                "obj": v,
                "speed": random.uniform(1.0, 2.0),
                "path": selected_path,
                "target_index": (start_index + 1) % len(selected_path)
            })
    
    def update_visitor(self):
            for v in self.visitors:
                obj = v["obj"]
                speed = v["speed"]
                target_index = v["target_index"]
                current_path = v["path"]

                cx, cy, cz = obj.global_position
                tx, ty, tz = current_path[target_index]

                dir_x = tx - cx
                dir_y = ty - cy
                dir_z = tz - cz
                dist = math.sqrt(dir_x**2 + dir_y**2 + dir_z**2)

                move_step = speed * self.delta_time

                if dist <= move_step or dist < 0.2:
                    obj.set_position([tx, ty, tz])
                    v["target_index"] = (target_index + 1) % len(current_path)
                    
                    continue

                dir_x /= dist
                dir_y /= dist
                dir_z /= dist
                
                cx += dir_x * speed * self.delta_time
                cy += dir_y * speed * self.delta_time
                cz += dir_z * speed * self.delta_time

                angle = math.atan2(dir_x, dir_z)
                obj.local_matrix = Matrix.make_identity() 
                obj.rotate_y(angle)
                obj.set_position([cx,cy,cz])
    
    def initialize(self):
        print("Initializing program...")
        self.renderer = Renderer()
        self.scene = Scene()
        self.camera = Camera(aspect_ratio=800/600)
        self.rig = MovementRig()
        self.rig.add(self.camera)
        self.scene.add(self.rig)
        self.rig.set_position([0, 1, 20])

        self.helper = ObjectHelper()

        self.all_paths = paths

        self.add_visitor()

        sky_geometry = SphereGeometry(radius=80)
        sky_material = TextureMaterial(texture=Texture(file_name="textures/sky.jpg"))
        sky = Mesh(sky_geometry, sky_material)
        self.scene.add(sky)
        
        grass_geometry = RectangleGeometry(width=160, height=160)
        grass_material = PhongTextureMaterial(
            texture=Texture(file_name="textures/grass.jpg"),
            property_dict={"repeatUV": [160, 160]},
            number_of_light_sources=2,
            use_shadow=True
        )
        grass = Mesh(grass_geometry, grass_material)
        grass.set_position([0, -0.1, 0])
        grass.rotate_x(-math.pi/2)
        self.scene.add(grass)

        self.ambient_light = AmbientLight(color=[0.3, 0.3, 0.35])
        self.scene.add(self.ambient_light)

        self.sun_light = DirectionalLight(color=[1.0, 1.0, 0.9], direction=[-1, -1, -1])
        self.scene.add(self.sun_light)

        self.renderer.enable_shadows(self.sun_light, strength=0.5)

        self.sun = Mesh(SphereGeometry(2,32), nsm(property_dict={"baseColor": [1, 1, 0.2]}))
        self.sun.set_position([0, 8, 0])
        self.scene.add(self.sun)

        brick_tex = Texture("textures/brick.jpg")
        fl2_tex = Texture("textures/floor2.png")
        fl3_tex = Texture("textures/floor3.png")
        bounder_wall_tex = Texture("textures/bounder_wall.jpg")
        path_tex= Texture(file_name="textures/path.jpg")

        floor1_length =  14
        floor2_length =  6
        floor3_length =  4
        addition_length = 5

        gate_data = [
            [brick_tex, floor1_length, [0, 0, 0]],
            [brick_tex, floor1_length, [3.875, 0, 0]],
            [brick_tex, floor1_length, [-3.875, 0, 0]],
            [brick_tex, floor1_length + addition_length, [10.375, 0, -addition_length/2]],
            [brick_tex, floor1_length + addition_length, [-10.375, 0, -addition_length/2]],

            [fl2_tex, floor2_length, [0, 3, 0]],
            [fl2_tex, floor2_length, [3.875, 3, 0]],
            [fl2_tex, floor2_length, [-3.875, 3, 0]],

            [fl3_tex, floor3_length, [0, 6, 0]],
        ]

        sgate_pos = [[24.625, 0, 6],[-24.625, 0, 6]]
        for pos in sgate_pos:
            sg = self.helper.make_secondary_gate(fl2_tex, 2)
            sg.set_position(pos)
            self.scene.add(sg)


        for tex, length, pos in gate_data:
            gate = self.helper.make_gate(tex, length)
            gate.set_position(pos)
            self.scene.add(gate)

        gate_data1 = [
            [brick_tex, 0.75, [-9.125,0,-13.625]],
            [brick_tex, 0.75, [9.125,0,-13.625]],
        ]

        for tex, length, pos in gate_data1:
            gate = self.helper.make_gate(tex, length)
            gate.rotate_y(math.pi/2)
            gate.set_position(pos)
            self.scene.add(gate)
        
        box_data = [
            [brick_tex,1.75, 3, 22.25, [-12.125, 1.5, -4.125]],
            [brick_tex,1.75, 3, 22.25, [12.125, 1.5, -4.125]],
            [brick_tex,3.25, 3, floor1_length, [-7.125, 1.5, 0]],
            [brick_tex,3.25, 3, floor1_length, [7.125, 1.5, 0]],
            [brick_tex,1, 3, floor1_length, [-1.825, 1.5, 0]],
            [brick_tex,1, 3, floor1_length, [1.825, 1.5, 0]],

            #cover behind back gate
            [brick_tex,1.75, 3, 0.75, [-10.375, 1.5, -14.875]],
            [brick_tex,1.75, 3, 0.75, [10.375, 1.5, -14.875]],

            #cover top back gate
            [brick_tex,1.75, 1, 2.5, [-10.375, 2.5, -13.25]],
            [brick_tex,1.75, 1, 2.5, [10.375, 2.5, -13.25]],
            
            #wall inside sec gate
            [bounder_wall_tex,10, 2, 1, [18, 1, 6.5]],
            [bounder_wall_tex,10, 2, 1, [-18, 1, 6.5]],

            #wall outside sec gate
            [bounder_wall_tex,2, 2, 1, [27.25, 1, 6.5]],
            [bounder_wall_tex,2, 2, 1, [-27.25, 1, 6.5]],

            #back wall
            [bounder_wall_tex,58.5, 2, 1, [0, 1, -26.5]],

            [fl2_tex,1, 3, floor2_length, [-1.825, 4.5, 0]],
            [fl2_tex,1, 3, floor2_length, [1.825, 4.5, 0]],
        ]

        for tex,width,height,depth,pos in box_data:
            box = self.helper.make_box(width,height,depth,1,tex)
            box.set_position(pos)
            self.scene.add(box)

        vertical_box_data = [
            [bounder_wall_tex,34, 2, 1, [28.75, 1, -10]],
            [bounder_wall_tex,34, 2, 1, [-28.75, 1, -10]],
        ]

        for tex,width,height,depth,pos in vertical_box_data:
            box = self.helper.make_box(width,height,depth,1,tex)
            box.rotate_y(math.pi/2)
            box.set_position(pos)
            self.scene.add(box)
 
        fence_data = [
            (26, [0,3,6.95],0),
            (2, [12.95,3,6],math.pi/2),
            (2, [-12.95,3,6],math.pi/2),
            (18.25, [12.95,3,-6.125],math.pi/2),
            (18.25, [-12.95,3,-6.125],math.pi/2),
            (4.25, [10.875,3,-15.2],0),
            (4.25, [-10.875,3,-15.2],0),
            (8.25, [8.8,3,-11.125],math.pi/2),
            (8.25, [-8.8,3,-11.125],math.pi/2),
            (17.5, [0,3,-6.95],0),

            (10.75, [0,6,-2.95],0),
            (10.75, [0,6,2.95],0),
            (6, [-5.45,6,0],math.pi/2),
            (6, [5.45,6,0],math.pi/2),
        ]

        for len,pos,ang in fence_data:
            f = self.helper.make_fence(len)
            f.rotate_y(ang)
            f.set_position(pos)
            self.scene.add(f)

        roof_color_1 = [0.67, 0.27, 0.16]
        roof_color_2 = [1, 0.56, 0.1]

        roof1 = Mesh(BoxGeometry(5.5, 0.5, 5.5),
                    SurfaceMaterial(property_dict={"baseColor": roof_color_1}))
        roof1.set_position([0, 9.25, 0])
        self.scene.add(roof1)

        corner_positions = [
                    [[ 2.55, 9.5,  2.55],0],
                    [[-2.55, 9.5,  2.55],-math.pi/2],
                    [[ 2.55, 9.5, -2.55],math.pi/2],
                    [[-2.55, 9.5, -2.55],math.pi],

                    [[ 2.05, 11,  2.05],0],
                    [[-2.05, 11,  2.05],-math.pi/2],
                    [[ 2.05, 11, -2.05],math.pi/2],
                    [[-2.05, 11, -2.05],math.pi],
                    
                    [[ 0.4, 12, 0],math.pi/4],
                    [[-0.4, 12, 0],5 * math.pi/4 ],
                ]

        for pos,ang in corner_positions:
            corner_obj = self.helper.make_corner(2)  
            corner_obj.rotate_y(ang)
            corner_obj.set_position(pos)
            self.scene.add(corner_obj)


        roof_base = Mesh(BoxGeometry(2.5,1,2.5),SurfaceMaterial(property_dict={"baseColor": roof_color_2}))
        roof_base.set_position([0,10,0])
        self.scene.add(roof_base)

        roof2 = Mesh(BoxGeometry(4.5,0.5,4.5),SurfaceMaterial(property_dict={"baseColor": roof_color_1}))
        roof2.set_position([0,10.75,0])
        self.scene.add(roof2)

        roof3 = Mesh(CylindricalGeometry(1,2.5,1,4,2),SurfaceMaterial(property_dict={"baseColor": roof_color_1}))
        roof3.rotate_y(math.pi/4)
        roof3.set_position([0,11.5,0])
        self.scene.add(roof3)

        path_geo1 = RectangleGeometry(width=58.5, height=2)
        path_mat1 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [58.5, 2]})

        path_geo2 = RectangleGeometry(width=10, height=50)
        path_mat2 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [10, 50]})

        path_geo3 = RectangleGeometry(width=3.25, height=40.25)
        path_mat3 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [3.25, 40.25]})

        path_geo4 = RectangleGeometry(width=3.25, height=50)
        path_mat4 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [3.25, 50]})

        path_geo5 = RectangleGeometry(width=52.5, height=10)
        path_mat5 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [52.5, 10]})

        path_geo6 = RectangleGeometry(width=52.5, height=6)
        path_mat6 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [52.5, 6]})

        path_geo7 = RectangleGeometry(width=49, height=1.5)
        path_mat7 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [49, 1.5]})

        path_geo8 = RectangleGeometry(width=21.5, height=3.25)
        path_mat8 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [21.5, 3.25]})

        path_geo9 = RectangleGeometry(width=1.5, height=22.25)
        path_mat9 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [1.5, 22.25]})

        path_geo10 = RectangleGeometry(width=29, height=1.5)
        path_mat10 = PhongTextureMaterial(path_tex,property_dict={"repeatUV": [29, 1.5]})

        path_data = [
            [path_geo1, path_mat1, [0, 0, (floor1_length/2 + 1)]],
            [path_geo2, path_mat2, [0, 0, 0]],
            [path_geo3, path_mat3, [10.375, 0, 4.875]],
            [path_geo3, path_mat3, [-10.375, 0, 4.875]],
            [path_geo4, path_mat4, [24.625, 0, 0]],
            [path_geo4, path_mat4, [-24.625, 0, 0]],
            [path_geo5, path_mat5, [0, 0, 20]],
            [path_geo6, path_mat6, [0, 0, -22]],
            [path_geo7, path_mat7, [0, 0, 2.25]],
            [path_geo8, path_mat8, [0,0,-13.625]],
            [path_geo9, path_mat9, [-13.75 ,0,-4.125]],
            [path_geo9, path_mat9, [13.75 ,0,-4.125]],
            [path_geo10, path_mat10, [0,0,-16]],
        ]

        for geo, mat, pos in path_data:
            path = Mesh(geo, mat)
            path.set_position(pos)
            path.rotate_x(-math.pi / 2)
            self.scene.add(path)


        flag = self.helper.make_flag(1)
        flag.set_position([-6.5,3,0])
        self.scene.add(flag)

        flag = self.helper.make_flag(2)
        flag.set_position([-8.5,3,0])
        self.scene.add(flag)

        stair1 = self.helper.make_stair(3,2)
        stair1.set_position([13.365,2.75,4])
        self.scene.add(stair1)

        stair2 = self.helper.make_stair(3,2)
        stair2.rotate_y(math.pi)
        stair2.set_position([-13.365,2.75,4])
        self.scene.add(stair2)
 
        tree_data = [
            ["me",[18,0,-4]],
            ["me",[-18,0,-4]],
            ["sm",[-10,0,-18]],
            ["sm",[10,0,-18]],
            ["sm",[21,0,-15]],
            ["sm",[-21,0,-15]],
        ]

        for type,pos in tree_data:
            tree = self.helper.make_tree(type)
            tree.set_position(pos)
            self.scene.add(tree)

    def update(self):
        day_speed = 0.05
        theta = (self.time * day_speed) % math.pi
        sun_x = -30.0 * math.cos(theta)
        sun_y = 5.0 + 25.0 * math.sin(theta)
        sun_z = 40.0 * math.cos(theta)
        self.sun.set_position([sun_x, sun_y, sun_z])
        target = [0.0, 0.0, 0.0]
        dir_x = target[0]- sun_x
        dir_y = target[1]- sun_y
        dir_z = target[2]- sun_z
        self.sun_light.set_direction([dir_x, dir_y, dir_z])
        self.update_visitor()


        self.rig.update(self.input, self.delta_time)
        self.renderer.render(self.scene, self.camera)


# Instantiate this class and run the program
Example(screen_size=[800, 600]).run()
