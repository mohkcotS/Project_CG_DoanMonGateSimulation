import random
from py3d.core_ext.object3d import Object3D
from py3d.core_ext.mesh import Mesh
from py3d.core_ext.texture import Texture
from py3d.geometry.box import BoxGeometry
from py3d.geometry.cylindrical import CylindricalGeometry
from py3d.geometry.rectangle import RectangleGeometry
from py3d.geometry.sphere import SphereGeometry
from py3d.material.phongSurface import SurfaceMaterial
from py3d.geometry.half_cylinder import HalfCylinderGeometry
import math
from py3d.material.phongTexture import PhongTextureMaterial

class ObjectHelper:
    def __init__(self):
        self.head_geo = SphereGeometry(0.15,8,6)
        self.head_mat = SurfaceMaterial(property_dict={"baseColor": [0.95, 0.8, 0.6]})

        self.body_geo = BoxGeometry(0.3,1,0.2)

        self.lotus_geo1 = BoxGeometry(0.15,0.15,0.15)
        self.lotus_geo2 = BoxGeometry(0.2,0.2,0.2)
        self.lotus_mat = SurfaceMaterial(property_dict={"baseColor": [0.87, 0.1, 0.36]})

        self.lotus_base_geo = BoxGeometry(0.05, 0.05, 0.05)
        self.lotus_base_mat = SurfaceMaterial(property_dict={"baseColor": [0, 0, 0]})
        
        self.fence_post_geo = BoxGeometry(0.15, 0.75, 0.15)
        self.fence_mat = SurfaceMaterial(property_dict={"baseColor": [1, 0.75, 0.2]})

        self.stair_tex = Texture(file_name="textures/red_brick2.jpg")
        self.fence_tex = Texture(file_name="textures/fence.png")
        self.stair_side_mat = PhongTextureMaterial(self.fence_tex)

        self.corner_base_geo = BoxGeometry(0.2, 0.1, 0.2)
        self.corner_top_geo = BoxGeometry(0.1, 0.1, 0.1)

        self.corner_base_geo1 = BoxGeometry(0.4, 0.2, 0.4)
        self.corner_top_geo1 = BoxGeometry(0.2, 0.2, 0.2)

        self.corner_mat = SurfaceMaterial(property_dict={"baseColor": [0.22, 0.07, 0.04]})

        self.sec_gate_roof_mat = SurfaceMaterial(property_dict={"baseColor": [0.67, 0.27, 0.16]})
        self.sec_gate_base_mat = SurfaceMaterial(property_dict={"baseColor": [1,0.56,0.1]})

        self.flower_body_geo = BoxGeometry(0.02, 0.2, 0.02)
        self.flower_body_mat = SurfaceMaterial(property_dict={"baseColor": [0.52,0.69,0.1]})

        self.flower_head_geo = SphereGeometry(0.05,8,6)

        self.sm_tree_body_geo = BoxGeometry(0.4, 2, 0.4)
        self.me_tree_body_geo = BoxGeometry(1, 8, 1)

        self.sm_tree_head_geo = SphereGeometry(1.5, 6, 8)
        self.me_tree_head_geo = SphereGeometry(4, 6, 8)

        self.tree_head_mat = SurfaceMaterial(property_dict={"baseColor": [0.13, 0.55, 0.13]})
        self.tree_body_mat = SurfaceMaterial(property_dict={"baseColor": [0.67, 0.27, 0.16]})

        self.color_mat = []

        for i in range(20):
            color = [random.uniform(0,1),random.uniform(0,1),random.uniform(0,1)]
            self.color_mat.append(SurfaceMaterial(property_dict={"baseColor": color}))

        self.geometry_cache = {}
    
    def get_cached_rect_geometry(self, width, height):
        key = f"{width}_{height}"
        if key not in self.geometry_cache:
            self.geometry_cache[key] = RectangleGeometry(width=width, height=height)
            
        return self.geometry_cache[key]

    def make_fence(self,length):
        fence = Object3D()

        post_size = 0.15             
        offset = post_size / 2   

        row = Mesh(BoxGeometry(length, 0.4, 0.05), self.fence_mat)
        row.set_position([0, 0.3, 0])
        fence.add(row)

        num_segments = int(round(length / 2)) 
        actual_step = length / num_segments
        start_x = -length / 2

        for i in range(num_segments + 1):
            x = start_x + (i * actual_step)
            
            if i == 0: 
                x += offset 
            elif i == num_segments:
                x -= offset 

            col = Mesh(self.fence_post_geo, self.fence_mat)
            col.set_position([x, 0.375, 0])
            fence.add(col)

            lotus = Mesh(self.lotus_geo2, self.lotus_mat)
            lotus.set_position([x, 0.725, 0])
            fence.add(lotus)

        return fence

    def make_flag(self,type):
        flag = Object3D()
        
        col = Mesh(BoxGeometry(0.1, 7, 0.1), SurfaceMaterial(property_dict={"baseColor": [0.9, 0.9, 0.9]}))
        col.set_position([0, 3.5, 0]) 
        flag.add(col)

        if type == 1:
            main = Mesh(RectangleGeometry(3, 2),  PhongTextureMaterial(Texture("textures/vn_flag.jpg")))
            main.set_position([1.5, 6, 0]) 
        else:
            main = Mesh(RectangleGeometry(2, 2),PhongTextureMaterial(Texture("textures/five_color_flag.png")))
            main.set_position([0, 5.5, 0.11]) 

        flag.add(main)

        return flag

    def make_gate(self, texture_input, length):
        gate = Object3D()
        def add_part(w, h, d, pos, rot_z=0):
            part = self.make_box(w, h, d, type=1, texture_fb=texture_input)
            part.set_position(pos)
            if rot_z:
                part.rotate_z(rot_z)
            gate.add(part)

        add_part(0.75, 2, length, [-1.25, 1, 0])
        add_part(0.75, 2, length, [ 1.25, 1, 0])

        add_part(3.25, 1, length, [0, 2.5, 0])

        arch_uv = [math.pi, length] 
        arch_geo = HalfCylinderGeometry(1, length, 36, 30, False)
        arch_mat = PhongTextureMaterial(texture=texture_input, property_dict={"repeatUV": arch_uv})
        
        arch = Mesh(arch_geo, arch_mat)
        arch.set_position([0, 1, 0]) 
        arch.rotate_x(math.pi / 2)   
        gate.add(arch)

        cover_data = [
            (1, 0.375, length, [-0.75, 1.925, 0], math.pi / 5),
            (1, 0.375, length, [ 0.75, 1.925, 0], -math.pi / 5),
        ]

        for w, h, d, pos, rz in cover_data:
            add_part(w, h, d, pos, rot_z=rz)

        return gate

    def make_box(self,width, height, depth, type=1,
                texture_fb=None, texture_lr=None, texture_tb=None):
        box = Object3D()

        if type == 1: #same texture for 3 faces
            mat_front_back = PhongTextureMaterial(texture=texture_fb, property_dict={"repeatUV": [width, height]})
            mat_left_right = PhongTextureMaterial(texture=texture_fb, property_dict={"repeatUV": [depth, height]})
            mat_top_bottom = PhongTextureMaterial(texture=texture_fb, property_dict={"repeatUV": [width, depth]})

        elif type == 2: #different texture for 3 faces
            if not (texture_fb and texture_lr and texture_tb):
                raise ValueError("Type 2 requires texture_fb, texture_lr, texture_tb")

            mat_front_back = PhongTextureMaterial(texture=texture_fb, property_dict={"repeatUV": [width, height]})
            mat_left_right = PhongTextureMaterial(texture=texture_lr, property_dict={"repeatUV": [depth, height]})
            mat_top_bottom = PhongTextureMaterial(texture=texture_tb, property_dict={"repeatUV": [width, depth]})

        else:
            raise ValueError("Invalid type (must be 1 or 2)")

        geo_fb = self.get_cached_rect_geometry(width, height)
        geo_lr = self.get_cached_rect_geometry(depth, height)
        geo_tb = self.get_cached_rect_geometry(width, depth)

        front = Mesh(geo_fb, mat_front_back)
        front.set_position([0, 0, depth/2])
        box.add(front)

        back = Mesh(geo_fb, mat_front_back)
        back.set_position([0, 0, -depth/2])
        back.rotate_y(math.pi)
        box.add(back)

        right = Mesh(geo_lr, mat_left_right)
        right.set_position([width/2, 0, 0])
        right.rotate_y(math.pi/2)
        box.add(right)

        left = Mesh(geo_lr, mat_left_right)
        left.set_position([-width/2, 0, 0])
        left.rotate_y(-math.pi/2)
        box.add(left)

        top = Mesh(geo_tb, mat_top_bottom)
        top.set_position([0, height/2, 0])
        top.rotate_x(-math.pi/2)
        box.add(top)

        bottom = Mesh(geo_tb, mat_top_bottom)
        bottom.set_position([0, -height/2, 0])
        bottom.rotate_x(math.pi/2)
        box.add(bottom)

        return box


    def make_stair(self, height, depth):
        stairs = Object3D()

        step_height = 0.25
        step_width = 0.75
        step_num = int(height / step_height)
        
        for i in range(step_num):
            y = -step_height * i
            current_width = step_width * (i + 1)
            current_x = (step_width * i) / 2
            box = self.make_box(current_width, step_height, depth, 2, self.fence_tex, self.stair_tex, self.stair_tex)
            box.set_position([current_x, y, 0])
            stairs.add(box)
            
            if i < step_num - 1 and i % 2 == 1:

                lotus_x = (step_width * i) + step_width / 2
                lotus_y = y + step_height / 2 + 0.75
                
                for z_sign in [1, -1]:
                    z_pos = (depth / 2) * z_sign
                    
                    base = Mesh(self.lotus_base_geo, self.lotus_base_mat)
                    base.set_position([lotus_x, lotus_y - 0.025, z_pos])
                    stairs.add(base)
                    
                    flower = Mesh(self.lotus_geo1, self.lotus_mat)
                    flower.set_position([lotus_x, lotus_y + 0.075, z_pos])
                    stairs.add(flower)

        def add_cover(geo_size, pos, rot_z=0):
            geo = BoxGeometry(*geo_size)
            mesh = Mesh(geo, self.stair_side_mat)
            if rot_z:
                mesh.rotate_z(rot_z)
            mesh.set_position(pos)
            stairs.add(mesh)

        rot_angle = -math.pi / 10

        add_cover((9, 1,0.05), [4.125, -0.925,  depth/2], rot_angle)
        add_cover((9, 1,0.05), [4.125, -0.925, -depth/2], rot_angle)

        add_cover((0.75, 1,0.05), [8.25, -2.25,  depth/2])
        add_cover((0.75, 1,0.05), [8.25, -2.25, -depth/2])

        add_cover((0.5, 1,0.05), [-0.125, 0.5,  depth/2])
        add_cover((0.5, 1,0.05), [-0.125, 0.5, -depth/2])

        return stairs

    def make_visitor(self):
        visitor = Object3D()

        index = random.randint(0,19)

        body = Mesh(self.body_geo,self.color_mat[index])
        body.set_position([0,0.5,0])
        visitor.add(body)

        head = Mesh(self.head_geo,self.head_mat)
        head.set_position([0,1.2,0])
        visitor.add(head)

        return visitor

    def make_corner(self, type):
            corner = Object3D()
            if type == 1:
                geo_base = self.corner_base_geo
                geo_top = self.corner_top_geo
                pos_base = [0, 0.05, 0]
                pos_top = [0.05, 0.15, 0.05]
            else:
                geo_base = self.corner_base_geo1
                geo_top = self.corner_top_geo1
                pos_base = [0, 0.1, 0]      
                pos_top = [0.1, 0.3, 0.1] 

            obj1 = Mesh(geo_base, self.corner_mat)
            obj1.set_position(pos_base)
            
            obj2 = Mesh(geo_top, self.corner_mat)
            obj2.set_position(pos_top)
            
            corner.add(obj1)
            corner.add(obj2)
            
            return corner

    def make_secondary_gate(self,texture,length):
        gate = Object3D()
        main = self.make_gate(texture,length)
        gate.add(main)

        box_h = 0.4
        roof_h = 0.2
        h = 3

        data = [(3.25,2), (2.25,1.5), (1.5,1)]

        for x,z in data:
            h += box_h/2

            box = Mesh(BoxGeometry(x-0.5,box_h,z-0.5),self.sec_gate_base_mat ) 
            box.set_position([0,h,0])
            gate.add(box)

            h = h + box_h/2 + roof_h/2

            roof = Mesh(BoxGeometry(x,roof_h,z),self.sec_gate_roof_mat ) 
            roof.set_position([0,h,0])
            gate.add(roof)

            h += roof_h/2

            x_pos = x/2 - 0.1
            z_pos = z/2 - 0.1

            corner_data =[([x_pos,h,z_pos],0),([-x_pos,h,z_pos],-math.pi/2),([-x_pos,h,-z_pos],math.pi),([x_pos,h,-z_pos],math.pi/2)] 

            for pos,ang in corner_data:
                corner = self.make_corner(1)
                corner.rotate_y(ang)
                corner.set_position(pos)
                gate.add(corner)

        top = Mesh(CylindricalGeometry(0.3,0.6,0.2,4,2),self.sec_gate_roof_mat)
        top.rotate_y(math.pi /4)
        top.set_position([0,4.9,0])   
        gate.add(top) 

        top_corner_data = [([-0.1,5,0],5 * math.pi/4),([0.1,5,0],math.pi/4)]
        for pos,ang in top_corner_data:
                corner = self.make_corner(1)
                corner.rotate_y(ang)
                corner.set_position(pos)
                gate.add(corner)

        return gate

    def make_tree(self,type):
        tree = Object3D()

        if type == "sm":
            body = Mesh(self.sm_tree_body_geo,self.tree_body_mat)
            body.set_position([0,1,0])

            head = Mesh(self.sm_tree_head_geo,self.tree_head_mat)
            head.set_position([0,2.75,0])
        else:
            body = Mesh(self.me_tree_body_geo,self.tree_body_mat)
            body.set_position([0,3,0])

            head = Mesh(self.me_tree_head_geo,self.tree_head_mat)
            head.set_position([0,10,0])

        tree.add(body)
        tree.add(head)

        return tree