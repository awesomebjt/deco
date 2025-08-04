"""
Art Deco SunburstMotif Motif Class

This module contains a class for generating Art Deco sunburstmotif patterns
in both 3D (Blender) and 2D (matplotlib) representations.
"""

import bpy
import matplotlib.pyplot as plt
import numpy as np


class SunburstMotif:
    """
    Art Deco SunburstMotif motif generator.

    This class creates sunburstmotif patterns characteristic of the Art Deco 
    design movement of the 1920s and 1930s.
    """

    def __init__(self, width=10, height=10, segments=8):
        """
        Initialize the SunburstMotif motif generator.

        An iconic Art Deco design featuring rays or beams radiating outward from a central disk, symbolizing energy, vitality, and optimism. The sunburst motif captures the machine age's fascination with light and movement through geometric radiating lines.

        The pattern involves radiating lines, circular center, triangular rays, creating the distinctive
        geometric aesthetic that defined the Art Deco movement.

        Args:
            width (float): Width of the pattern in units
            height (float): Height of the pattern in units  
            segments (int): Number of pattern segments or repetitions
        """
        self.width = width
        self.height = height
        self.segments = segments

    def draw(self):
        """
        Generate the sunburstmotif pattern in a Blender 3D environment.

        This method uses the Blender Python API (bpy) to create 3D geometry
        representing the Art Deco sunburstmotif motif. The pattern will be
        constructed using Blender's mesh operations and modifiers.

        The 3D representation will include:
        - Geometric mesh construction using radiating lines, circular center, triangular rays
        - Appropriate materials and textures for Art Deco styling
        - Proper scaling and positioning in 3D space

        Returns:
            bpy.types.Object: The created Blender mesh object
        """
        # Create mesh data
        mesh = bpy.data.meshes.new(name="ArtDecoSunburst")
        obj = bpy.data.objects.new("ArtDecoSunburst", mesh)
        
        # Link object to scene
        bpy.context.collection.objects.link(obj)
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        
        # Calculate parameters
        center_radius = min(self.width, self.height) * 0.15  # Central disk radius
        outer_radius = min(self.width, self.height) * 0.5    # Maximum ray extension
        ray_count = self.segments * 2  # Double segments for alternating long/short rays
        
        # Lists to store vertices and faces
        verts = []
        faces = []
        
        # Create center point
        verts.append((0, 0, 0))
        center_idx = 0
        
        # Create central disk vertices
        disk_verts_start = len(verts)
        for i in range(ray_count):
            angle = (2 * np.pi * i) / ray_count
            x = center_radius * np.cos(angle)
            y = center_radius * np.sin(angle)
            verts.append((x, y, 0))
        
        # Create central disk faces
        for i in range(ray_count):
            next_i = (i + 1) % ray_count
            faces.append([center_idx, disk_verts_start + i, disk_verts_start + next_i])
        
        # Create radiating triangular rays
        ray_base_width = center_radius * 0.3  # Width of ray at the base
        
        for i in range(ray_count):
            angle = (2 * np.pi * i) / ray_count
            
            # Alternate between long and short rays for classic Art Deco variation
            if i % 2 == 0:
                ray_length = outer_radius
                ray_tip_width = ray_base_width * 0.1
            else:
                ray_length = outer_radius * 0.7
                ray_tip_width = ray_base_width * 0.2
            
            # Calculate perpendicular direction for ray width
            perp_angle = angle + np.pi / 2
            
            # Base vertices (at center disk edge)
            base_x = center_radius * np.cos(angle)
            base_y = center_radius * np.sin(angle)
            
            # Ray tip vertex
            tip_x = ray_length * np.cos(angle)
            tip_y = ray_length * np.sin(angle)
            
            # Width offset vectors
            width_x = ray_base_width * np.cos(perp_angle)
            width_y = ray_base_width * np.sin(perp_angle)
            
            tip_width_x = ray_tip_width * np.cos(perp_angle)
            tip_width_y = ray_tip_width * np.sin(perp_angle)
            
            # Create ray vertices
            v1_idx = len(verts)
            verts.append((base_x - width_x, base_y - width_y, 0))  # Base left
            verts.append((base_x + width_x, base_y + width_y, 0))  # Base right
            verts.append((tip_x + tip_width_x, tip_y + tip_width_y, 0))  # Tip right
            verts.append((tip_x - tip_width_x, tip_y - tip_width_y, 0))  # Tip left
            
            # Create ray faces (two triangles forming a tapered rectangle)
            faces.append([v1_idx, v1_idx + 1, v1_idx + 2])
            faces.append([v1_idx, v1_idx + 2, v1_idx + 3])
            
            # Add depth by extruding rays slightly
            depth = 0.1
            v2_idx = len(verts)
            verts.append((base_x - width_x, base_y - width_y, depth))
            verts.append((base_x + width_x, base_y + width_y, depth))
            verts.append((tip_x + tip_width_x, tip_y + tip_width_y, depth))
            verts.append((tip_x - tip_width_x, tip_y - tip_width_y, depth))
            
            # Top faces
            faces.append([v2_idx, v2_idx + 2, v2_idx + 1])
            faces.append([v2_idx, v2_idx + 3, v2_idx + 2])
            
            # Side faces
            faces.append([v1_idx, v2_idx, v2_idx + 1, v1_idx + 1])
            faces.append([v1_idx + 1, v2_idx + 1, v2_idx + 2, v1_idx + 2])
            faces.append([v1_idx + 2, v2_idx + 2, v2_idx + 3, v1_idx + 3])
            faces.append([v1_idx + 3, v2_idx + 3, v2_idx, v1_idx])
        
        # Update mesh
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        
        # Add Art Deco material
        mat = bpy.data.materials.new(name="ArtDecoSunburstMaterial")
        mat.use_nodes = True
        nodes = mat.node_tree.nodes
        
        # Clear default nodes
        nodes.clear()
        
        # Add shader nodes for metallic Art Deco finish
        output_node = nodes.new(type='ShaderNodeOutputMaterial')
        bsdf_node = nodes.new(type='ShaderNodeBsdfPrincipled')
        
        # Configure for brass/gold Art Deco aesthetic
        bsdf_node.inputs['Base Color'].default_value = (0.9, 0.7, 0.3, 1.0)  # Gold color
        bsdf_node.inputs['Metallic'].default_value = 0.9
        bsdf_node.inputs['Roughness'].default_value = 0.3
        
        # Link nodes
        mat.node_tree.links.new(bsdf_node.outputs['BSDF'], output_node.inputs['Surface'])
        
        # Assign material
        obj.data.materials.append(mat)
        
        # Add subdivision surface modifier for smoother appearance
        subsurf = obj.modifiers.new(name="Subdivision", type='SUBSURF')
        subsurf.levels = 1
        subsurf.render_levels = 2
        
        return obj

    def show(self):
        """
        Display the sunburstmotif pattern as a 2D visualization using matplotlib.

        This method creates a 2D representation of the Art Deco motif suitable
        for preview, documentation, or 2D applications. The visualization will
        show the characteristic radiating lines, circular center, triangular rays that define this pattern.

        The 2D representation will include:
        - Vector-based drawing of the pattern geometry
        - Appropriate styling with Art Deco color schemes
        - Clear geometric definition of the motif elements
        - Proper aspect ratio and scaling

        Returns:
            matplotlib.figure.Figure: The matplotlib figure containing the pattern
        """
        # Set up matplotlib with GTK3Agg backend for interactive display
        import matplotlib
        matplotlib.use('GTK3Agg')
        import matplotlib.pyplot as plt
        import matplotlib.patches as patches
        from matplotlib.collections import PatchCollection
        
        # Create figure and axis
        fig, ax = plt.subplots(1, 1, figsize=(10, 10))
        
        # Set equal aspect ratio
        ax.set_aspect('equal')
        
        # Calculate parameters matching the 3D version
        center_radius = min(self.width, self.height) * 0.15
        outer_radius = min(self.width, self.height) * 0.5
        ray_count = self.segments * 2  # Double segments for alternating rays
        
        # Art Deco color scheme
        gold_color = '#D4A76A'  # Art Deco gold
        dark_gold_color = '#B8860B'  # Darker gold for contrast
        background_color = '#1A1A1A'  # Dark background
        
        # Set background
        ax.set_facecolor(background_color)
        fig.patch.set_facecolor(background_color)
        
        # Create central disk
        center_circle = plt.Circle((0, 0), center_radius, 
                                 color=gold_color, 
                                 edgecolor=dark_gold_color,
                                 linewidth=2)
        ax.add_patch(center_circle)
        
        # Create radiating triangular rays
        ray_patches = []
        ray_base_width = center_radius * 0.3
        
        for i in range(ray_count):
            angle = (2 * np.pi * i) / ray_count
            
            # Alternate between long and short rays
            if i % 2 == 0:
                ray_length = outer_radius
                ray_tip_width = ray_base_width * 0.1
                color = gold_color
            else:
                ray_length = outer_radius * 0.7
                ray_tip_width = ray_base_width * 0.2
                color = dark_gold_color
            
            # Calculate perpendicular direction for ray width
            perp_angle = angle + np.pi / 2
            
            # Base vertices (at center disk edge)
            base_x = center_radius * np.cos(angle)
            base_y = center_radius * np.sin(angle)
            
            # Ray tip vertex
            tip_x = ray_length * np.cos(angle)
            tip_y = ray_length * np.sin(angle)
            
            # Width offset vectors
            width_x = ray_base_width * np.cos(perp_angle)
            width_y = ray_base_width * np.sin(perp_angle)
            
            tip_width_x = ray_tip_width * np.cos(perp_angle)
            tip_width_y = ray_tip_width * np.sin(perp_angle)
            
            # Create ray as a polygon (tapered rectangle)
            ray_vertices = [
                [base_x - width_x, base_y - width_y],  # Base left
                [base_x + width_x, base_y + width_y],  # Base right
                [tip_x + tip_width_x, tip_y + tip_width_y],  # Tip right
                [tip_x - tip_width_x, tip_y - tip_width_y]   # Tip left
            ]
            
            ray_polygon = patches.Polygon(ray_vertices, 
                                        closed=True,
                                        facecolor=color,
                                        edgecolor=dark_gold_color,
                                        linewidth=1)
            ax.add_patch(ray_polygon)
        
        # Add decorative inner circle with Art Deco styling
        inner_circle = plt.Circle((0, 0), center_radius * 0.5, 
                                fill=False,
                                edgecolor=dark_gold_color,
                                linewidth=2,
                                linestyle='--')
        ax.add_patch(inner_circle)
        
        # Add concentric rings for extra Art Deco detail
        for ring_scale in [0.3, 0.6]:
            ring_radius = outer_radius * ring_scale
            ring = plt.Circle((0, 0), ring_radius,
                            fill=False,
                            edgecolor=gold_color,
                            linewidth=1,
                            alpha=0.3,
                            linestyle=':')
            ax.add_patch(ring)
        
        # Set axis limits
        margin = outer_radius * 1.1
        ax.set_xlim(-margin, margin)
        ax.set_ylim(-margin, margin)
        
        # Remove axis ticks and labels for clean appearance
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['bottom'].set_visible(False)
        ax.spines['left'].set_visible(False)
        
        # Add title
        plt.title('Art Deco Sunburst Motif', 
                 fontsize=20, 
                 color=gold_color,
                 pad=20,
                 family='serif')
        
        # Tight layout
        plt.tight_layout()
        
        # Display the figure
        plt.show()
        
        return fig
