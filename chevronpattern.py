"""
Art Deco ChevronPattern Motif Class

This module contains a class for generating Art Deco chevronpattern patterns
in both 3D (Blender) and 2D (matplotlib) representations.
"""

import bpy
import matplotlib.pyplot as plt
import numpy as np


class ChevronPattern:
    """
    Art Deco ChevronPattern motif generator.

    This class creates chevronpattern patterns characteristic of the Art Deco 
    design movement of the 1920s and 1930s.
    """

    def __init__(self, width=10, height=10, segments=8):
        """
        Initialize the ChevronPattern motif generator.

        A classic Art Deco motif consisting of repeating inverted V shapes, creating dynamic angular zigzag patterns. The chevron pattern uses sharp geometric forms arranged in vertical or horizontal sequences, often resembling stylized mountains or arrows pointing upward.

        The pattern involves triangular segments, angular lines, V-shaped elements, creating the distinctive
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
        Generate the chevronpattern pattern in a Blender 3D environment.

        This method uses the Blender Python API (bpy) to create 3D geometry
        representing the Art Deco chevronpattern motif. The pattern will be
        constructed using Blender's mesh operations and modifiers.

        The 3D representation will include:
        - Geometric mesh construction using triangular segments, angular lines, V-shaped elements
        - Appropriate materials and textures for Art Deco styling
        - Proper scaling and positioning in 3D space

        Returns:
            bpy.types.Object: The created Blender mesh object
        """
        # Create mesh data
        mesh = bpy.data.meshes.new(name="ChevronPattern")
        obj = bpy.data.objects.new("ChevronPattern", mesh)
        
        # Link object to scene
        bpy.context.collection.objects.link(obj)
        
        # Calculate chevron dimensions
        chevron_width = self.width / self.segments
        chevron_height = self.height / 3  # Each chevron takes 1/3 of total height
        
        # Create vertices and faces for the chevron pattern
        verts = []
        faces = []
        
        # Generate multiple rows of chevrons
        rows = 3  # Number of vertical rows
        depth = 0.5  # Depth of the extrusion for 3D effect
        
        for row in range(rows):
            y_offset = row * chevron_height
            
            for i in range(self.segments + 1):
                x = i * chevron_width
                
                # Create V-shaped vertices (inverted V)
                # Bottom point of V
                verts.append((x, y_offset, 0))
                verts.append((x, y_offset, depth))
                
                # Top left of V
                if i > 0:
                    verts.append((x - chevron_width/2, y_offset + chevron_height, 0))
                    verts.append((x - chevron_width/2, y_offset + chevron_height, depth))
                
                # Top right of V
                if i < self.segments:
                    verts.append((x + chevron_width/2, y_offset + chevron_height, 0))
                    verts.append((x + chevron_width/2, y_offset + chevron_height, depth))
        
        # Create faces for the chevron pattern
        vert_idx = 0
        for row in range(rows):
            for i in range(self.segments):
                base_idx = row * (self.segments * 6) + i * 6
                
                if i == 0:
                    # First chevron in row
                    # Front face triangles
                    faces.append([base_idx, base_idx + 4, base_idx + 2])
                    
                    # Back face triangles
                    faces.append([base_idx + 1, base_idx + 3, base_idx + 5])
                    
                    # Side faces
                    faces.append([base_idx, base_idx + 1, base_idx + 5, base_idx + 4])
                    faces.append([base_idx + 2, base_idx + 4, base_idx + 5, base_idx + 3])
                    faces.append([base_idx, base_idx + 2, base_idx + 3, base_idx + 1])
                else:
                    # Regular chevrons - create triangular segments
                    # Use previous point as apex
                    prev_base = base_idx - 6
                    
                    # Front triangles
                    faces.append([prev_base + 4, base_idx + 4, base_idx + 2])
                    faces.append([prev_base + 4, base_idx + 2, prev_base + 2])
                    
                    # Back triangles  
                    faces.append([prev_base + 5, base_idx + 3, base_idx + 5])
                    faces.append([prev_base + 5, prev_base + 3, base_idx + 3])
                    
                    # Connect front to back
                    faces.append([prev_base + 2, base_idx + 2, base_idx + 3, prev_base + 3])
                    faces.append([base_idx + 2, base_idx + 4, base_idx + 5, base_idx + 3])
                    faces.append([prev_base + 4, prev_base + 5, base_idx + 5, base_idx + 4])
        
        # Update mesh with geometry
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        
        # Create Art Deco material
        mat = bpy.data.materials.new(name="ChevronPattern_Material")
        mat.use_nodes = True
        
        # Configure metallic Art Deco material
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        bsdf.inputs['Base Color'].default_value = (0.8, 0.65, 0.4, 1.0)  # Gold color
        bsdf.inputs['Metallic'].default_value = 0.9
        bsdf.inputs['Roughness'].default_value = 0.2
        
        # Assign material to object
        obj.data.materials.append(mat)
        
        # Set object as active and select it
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        
        return obj

    def show(self):
        """
        Display the chevronpattern pattern as a 2D visualization using matplotlib.

        This method creates a 2D representation of the Art Deco motif suitable
        for preview, documentation, or 2D applications. The visualization will
        show the characteristic triangular segments, angular lines, V-shaped elements that define this pattern.

        The 2D representation will include:
        - Vector-based drawing of the pattern geometry
        - Appropriate styling with Art Deco color schemes
        - Clear geometric definition of the motif elements
        - Proper aspect ratio and scaling

        Returns:
            matplotlib.figure.Figure: The matplotlib figure containing the pattern
        """
        # Use GTK3Agg backend for interactive display
        import matplotlib
        matplotlib.use('GTK3Agg')
        import matplotlib.pyplot as plt
        from matplotlib.patches import Polygon
        
        # Create figure and axis
        fig, ax = plt.subplots(1, 1, figsize=(10, 10))
        
        # Set up the plot
        ax.set_xlim(0, self.width)
        ax.set_ylim(0, self.height)
        ax.set_aspect('equal')
        
        # Art Deco color scheme
        primary_color = '#D4AF37'  # Gold
        secondary_color = '#1C1C1C'  # Black
        accent_color = '#8B7355'  # Dark gold
        
        # Calculate chevron dimensions
        chevron_width = self.width / self.segments
        chevron_height = self.height / 3
        
        # Draw chevron pattern - 3 rows of inverted V shapes
        for row in range(3):
            y_base = row * chevron_height
            
            for i in range(self.segments):
                x_base = i * chevron_width
                
                # Create inverted V shape (chevron)
                # Each chevron is made of two triangular segments
                
                # Left triangle of the chevron
                left_triangle = [
                    (x_base, y_base),  # Bottom left
                    (x_base + chevron_width/2, y_base + chevron_height),  # Top center
                    (x_base + chevron_width/2, y_base)  # Bottom center
                ]
                
                # Right triangle of the chevron
                right_triangle = [
                    (x_base + chevron_width/2, y_base),  # Bottom center
                    (x_base + chevron_width/2, y_base + chevron_height),  # Top center
                    (x_base + chevron_width, y_base)  # Bottom right
                ]
                
                # Alternate colors for visual interest
                if (i + row) % 2 == 0:
                    left_color = primary_color
                    right_color = accent_color
                else:
                    left_color = accent_color
                    right_color = primary_color
                
                # Draw the triangular segments
                left_poly = Polygon(left_triangle, facecolor=left_color, 
                                  edgecolor=secondary_color, linewidth=2)
                right_poly = Polygon(right_triangle, facecolor=right_color, 
                                   edgecolor=secondary_color, linewidth=2)
                
                ax.add_patch(left_poly)
                ax.add_patch(right_poly)
                
                # Add decorative lines for Art Deco detail
                # Vertical line at chevron peak
                ax.plot([x_base + chevron_width/2, x_base + chevron_width/2], 
                       [y_base, y_base + chevron_height], 
                       color=secondary_color, linewidth=1.5, linestyle='-')
                
                # Angular lines from base to peak
                ax.plot([x_base, x_base + chevron_width/2], 
                       [y_base, y_base + chevron_height], 
                       color=secondary_color, linewidth=1.5, linestyle='-')
                ax.plot([x_base + chevron_width, x_base + chevron_width/2], 
                       [y_base, y_base + chevron_height], 
                       color=secondary_color, linewidth=1.5, linestyle='-')
        
        # Add border frame - typical of Art Deco design
        border_width = 0.1
        border_rect = plt.Rectangle((border_width, border_width), 
                                  self.width - 2*border_width, 
                                  self.height - 2*border_width,
                                  fill=False, edgecolor=secondary_color, 
                                  linewidth=3)
        ax.add_patch(border_rect)
        
        # Remove axes for cleaner look
        ax.set_xticks([])
        ax.set_yticks([])
        
        # Set title
        plt.title('Art Deco Chevron Pattern', fontsize=16, fontweight='bold', 
                 pad=20, fontfamily='serif')
        
        # Set background
        fig.patch.set_facecolor('#F5F5DC')  # Beige background
        ax.set_facecolor('#F5F5DC')
        
        # Show the plot
        plt.tight_layout()
        plt.show()
        
        return fig

