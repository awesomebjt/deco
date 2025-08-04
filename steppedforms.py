"""
Art Deco SteppedForms Motif Class

This module contains a class for generating Art Deco steppedforms patterns
in both 3D (Blender) and 2D (matplotlib) representations.
"""

import bpy
import matplotlib.pyplot as plt
import numpy as np


class SteppedForms:
    """
    Art Deco SteppedForms motif generator.

    This class creates steppedforms patterns characteristic of the Art Deco 
    design movement of the 1920s and 1930s.
    """

    def __init__(self, width=10, height=10, segments=8):
        """
        Initialize the SteppedForms motif generator.

        Geometric patterns characterized by receding levels and tiered arrangements, often called ziggurats after ancient Mesopotamian architecture. These stepped forms create a sense of upward movement and architectural grandeur through repetitive horizontal layers that decrease in size.

        The pattern involves rectangular tiers, stepped pyramids, horizontal layers, creating the distinctive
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
        Generate the steppedforms pattern in a Blender 3D environment.

        This method uses the Blender Python API (bpy) to create 3D geometry
        representing the Art Deco steppedforms motif. The pattern will be
        constructed using Blender's mesh operations and modifiers.

        The 3D representation will include:
        - Geometric mesh construction using rectangular tiers, stepped pyramids, horizontal layers
        - Appropriate materials and textures for Art Deco styling
        - Proper scaling and positioning in 3D space

        Returns:
            bpy.types.Object: The created Blender mesh object
        """
        # Create lists to store vertices and faces
        verts = []
        faces = []
        
        # Calculate tier dimensions
        tier_height = self.height / self.segments
        base_width = self.width
        base_depth = self.width  # Square base for symmetry
        
        # Step reduction factor for each tier
        step_factor = 0.85  # Each tier is 85% the size of the one below
        
        # Create vertices for each tier
        vert_index = 0
        for tier in range(self.segments):
            # Calculate current tier dimensions
            current_width = base_width * (step_factor ** tier)
            current_depth = base_depth * (step_factor ** tier)
            z_offset = tier * tier_height
            
            # Create vertices for this tier's rectangular prism
            # Bottom face vertices
            half_w = current_width / 2
            half_d = current_depth / 2
            
            # Add 8 vertices for this tier (forming a rectangular prism)
            tier_verts = [
                # Bottom face
                (-half_w, -half_d, z_offset),
                (half_w, -half_d, z_offset),
                (half_w, half_d, z_offset),
                (-half_w, half_d, z_offset),
                # Top face
                (-half_w, -half_d, z_offset + tier_height),
                (half_w, -half_d, z_offset + tier_height),
                (half_w, half_d, z_offset + tier_height),
                (-half_w, half_d, z_offset + tier_height)
            ]
            
            verts.extend(tier_verts)
            
            # Create faces for this tier
            base_idx = vert_index
            
            # Bottom face (only for the base tier)
            if tier == 0:
                faces.append([base_idx, base_idx + 1, base_idx + 2, base_idx + 3])
            
            # Top face
            faces.append([base_idx + 4, base_idx + 7, base_idx + 6, base_idx + 5])
            
            # Side faces
            faces.append([base_idx, base_idx + 4, base_idx + 5, base_idx + 1])  # Front
            faces.append([base_idx + 2, base_idx + 6, base_idx + 7, base_idx + 3])  # Back
            faces.append([base_idx + 3, base_idx + 7, base_idx + 4, base_idx])  # Left
            faces.append([base_idx + 1, base_idx + 5, base_idx + 6, base_idx + 2])  # Right
            
            vert_index += 8
        
        # Create mesh
        mesh = bpy.data.meshes.new(name="SteppedForms")
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        
        # Create object from mesh
        obj = bpy.data.objects.new("SteppedForms", mesh)
        bpy.context.collection.objects.link(obj)
        
        # Set object as active and select it
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        
        # Apply smooth shading
        bpy.ops.object.shade_smooth()
        
        # Create and apply Art Deco material
        mat = bpy.data.materials.new(name="ArtDecoSteppedForms")
        mat.use_nodes = True
        
        # Get the principled BSDF node
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        
        # Set material properties for Art Deco metallic finish
        bsdf.inputs["Base Color"].default_value = (0.7, 0.6, 0.4, 1.0)  # Warm bronze color
        bsdf.inputs["Metallic"].default_value = 0.8
        bsdf.inputs["Roughness"].default_value = 0.3
        bsdf.inputs["Specular IOR Level"].default_value = 0.5
        
        # Assign material to object
        obj.data.materials.append(mat)
        
        return obj

    def show(self):
        """
        Display the steppedforms pattern as a 2D visualization using matplotlib.

        This method creates a 2D representation of the Art Deco motif suitable
        for preview, documentation, or 2D applications. The visualization will
        show the characteristic rectangular tiers, stepped pyramids, horizontal layers that define this pattern.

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
        import matplotlib.patches as patches
        from matplotlib.patches import Rectangle, Polygon
        
        # Create figure and axis
        fig, ax = plt.subplots(1, 1, figsize=(10, 10))
        
        # Set Art Deco color scheme
        background_color = '#1a1a1a'  # Dark background
        tier_colors = [
            '#D4AF37',  # Gold
            '#C9A961',  # Light bronze
            '#B8926A',  # Medium bronze
            '#A67C52',  # Dark bronze
            '#8B6B42',  # Darker bronze
            '#705A36',  # Even darker bronze
            '#5A4A2E',  # Very dark bronze
            '#453A26'   # Darkest bronze
        ]
        
        # Set background
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor(background_color)
        
        # Calculate tier dimensions
        tier_height = self.height / self.segments
        base_width = self.width
        step_factor = 0.85  # Each tier is 85% the size of the one below
        
        # Draw stepped pyramid from side view (profile)
        y_offset = 0
        for tier in range(self.segments):
            # Calculate current tier width
            current_width = base_width * (step_factor ** tier)
            
            # Calculate x position to center the tier
            x_offset = (base_width - current_width) / 2
            
            # Get color for this tier (cycle if more tiers than colors)
            color = tier_colors[tier % len(tier_colors)]
            
            # Create rectangle for this tier
            rect = Rectangle(
                (x_offset, y_offset),
                current_width,
                tier_height,
                facecolor=color,
                edgecolor='#FFD700',  # Gold edge
                linewidth=1.5
            )
            ax.add_patch(rect)
            
            # Add decorative line pattern on each tier
            # Create horizontal lines for Art Deco detail
            num_lines = 3
            for i in range(1, num_lines + 1):
                line_y = y_offset + (tier_height * i / (num_lines + 1))
                ax.plot(
                    [x_offset + current_width * 0.1, x_offset + current_width * 0.9],
                    [line_y, line_y],
                    color='#2a2a2a',
                    linewidth=0.5,
                    alpha=0.5
                )
            
            y_offset += tier_height
        
        # Add isometric/3D effect with side panels
        # Draw right side panels to create depth
        y_offset = 0
        depth_factor = 0.2  # Depth as proportion of width
        for tier in range(self.segments):
            current_width = base_width * (step_factor ** tier)
            x_offset = (base_width - current_width) / 2
            
            # Calculate depth for perspective
            depth = current_width * depth_factor
            
            # Create polygon for side panel
            side_panel = Polygon([
                (x_offset + current_width, y_offset),  # Bottom right
                (x_offset + current_width + depth, y_offset + depth * 0.5),  # Bottom right perspective
                (x_offset + current_width + depth, y_offset + tier_height + depth * 0.5),  # Top right perspective
                (x_offset + current_width, y_offset + tier_height)  # Top right
            ],
            facecolor=tier_colors[tier % len(tier_colors)],
            edgecolor='#FFD700',
            alpha=0.6,
            linewidth=1
            )
            ax.add_patch(side_panel)
            
            y_offset += tier_height
        
        # Add title and labels
        ax.text(
            base_width / 2, 
            self.height + 0.5,
            'ART DECO STEPPED FORMS',
            fontsize=20,
            fontweight='bold',
            color='#FFD700',
            ha='center',
            fontfamily='serif'
        )
        
        # Add subtitle
        ax.text(
            base_width / 2,
            -0.8,
            'ZIGGURAT MOTIF',
            fontsize=14,
            color='#C9A961',
            ha='center',
            fontfamily='serif',
            style='italic'
        )
        
        # Set axis properties
        ax.set_xlim(-1, base_width + base_width * depth_factor + 1)
        ax.set_ylim(-2, self.height + 2)
        ax.set_aspect('equal')
        
        # Remove axis ticks and labels
        ax.set_xticks([])
        ax.set_yticks([])
        
        # Add decorative border
        border_rect = Rectangle(
            (-0.5, -1.5),
            base_width + base_width * depth_factor + 1,
            self.height + 3,
            fill=False,
            edgecolor='#FFD700',
            linewidth=3
        )
        ax.add_patch(border_rect)
        
        # Add inner border for Art Deco double-line effect
        inner_border = Rectangle(
            (-0.3, -1.3),
            base_width + base_width * depth_factor + 0.6,
            self.height + 2.6,
            fill=False,
            edgecolor='#C9A961',
            linewidth=1.5
        )
        ax.add_patch(inner_border)
        
        # Show the plot
        plt.tight_layout()
        plt.show()
        
        return fig
