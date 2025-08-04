"""
Art Deco FanPattern Motif Class

This module contains a class for generating Art Deco fanpattern patterns
in both 3D (Blender) and 2D (matplotlib) representations.
"""

import bpy
import matplotlib.pyplot as plt
import numpy as np


class FanPattern:
    """
    Art Deco FanPattern motif generator.

    This class creates fanpattern patterns characteristic of the Art Deco 
    design movement of the 1920s and 1930s.
    """

    def __init__(self, width=10, height=10, segments=8):
        """
        Initialize the FanPattern motif generator.

        An elegant Art Deco motif inspired by decorative fans, featuring radiating segments that spread outward from a central point. The fan pattern combines curved and straight lines to create sophisticated geometric compositions reminiscent of peacock feathers or shell forms.

        The pattern involves radiating segments, curved arcs, semicircular arrangements, creating the distinctive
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
        Generate the fanpattern pattern in a Blender 3D environment.

        This method uses the Blender Python API (bpy) to create 3D geometry
        representing the Art Deco fanpattern motif. The pattern will be
        constructed using Blender's mesh operations and modifiers.

        The 3D representation will include:
        - Geometric mesh construction using radiating segments, curved arcs, semicircular arrangements
        - Appropriate materials and textures for Art Deco styling
        - Proper scaling and positioning in 3D space

        Returns:
            bpy.types.Object: The created Blender mesh object
        """
        # Create mesh data
        mesh = bpy.data.meshes.new(name="ArtDecoFanPattern")
        obj = bpy.data.objects.new("ArtDecoFanPattern", mesh)
        
        # Link object to scene
        bpy.context.collection.objects.link(obj)
        
        # Calculate fan parameters
        radius = min(self.width, self.height) / 2
        angle_step = np.pi / (self.segments - 1)  # Fan spans 180 degrees
        depth = 0.5  # Thickness of the fan
        
        # Create vertices and faces
        verts = []
        faces = []
        
        # Center point (origin)
        verts.append((0, 0, 0))
        verts.append((0, 0, depth))
        
        # Create fan segments with curved arcs
        for i in range(self.segments):
            angle = i * angle_step
            
            # Create curved segments with multiple subdivisions for smooth arcs
            subdivisions = 8
            for j in range(subdivisions + 1):
                # Calculate position along the arc
                t = j / subdivisions
                
                # Create a curved profile using quadratic interpolation
                # This creates the characteristic Art Deco curved fan blade
                curve_factor = 1.0 - (t * 0.3)  # Slight inward curve
                r = radius * t * curve_factor
                
                # Front face vertices
                x = r * np.cos(angle)
                y = r * np.sin(angle)
                verts.append((x, y, 0))
                
                # Back face vertices
                verts.append((x, y, depth))
        
        # Calculate vertices per segment
        verts_per_segment = (subdivisions + 1) * 2
        
        # Create faces for each segment
        for i in range(self.segments):
            segment_start = 2 + i * verts_per_segment
            
            # Create triangular faces from center to first ring
            if i < self.segments - 1:
                # Front face
                faces.append([0, segment_start, segment_start + verts_per_segment])
                # Back face
                faces.append([1, segment_start + verts_per_segment + 1, segment_start + 1])
            
            # Create quad faces along the segment
            for j in range(subdivisions):
                v1 = segment_start + j * 2
                v2 = v1 + 2
                v3 = v1 + 3
                v4 = v1 + 1
                
                # Front face quad
                if j < subdivisions and i < self.segments - 1:
                    next_v1 = segment_start + verts_per_segment + j * 2
                    next_v2 = next_v1 + 2
                    faces.append([v1, v2, next_v2, next_v1])
                
                # Back face quad
                if j < subdivisions and i < self.segments - 1:
                    next_v3 = segment_start + verts_per_segment + j * 2 + 1
                    next_v4 = next_v3 + 2
                    faces.append([v4, next_v3, next_v4, v3])
                
                # Side faces
                if j < subdivisions:
                    faces.append([v1, v4, v3, v2])
        
        # Create outer arc face
        for i in range(self.segments - 1):
            segment_start = 2 + i * verts_per_segment
            next_segment_start = segment_start + verts_per_segment
            
            # Get the outer vertices
            v1 = segment_start + subdivisions * 2
            v2 = v1 + 1
            v3 = next_segment_start + subdivisions * 2
            v4 = v3 + 1
            
            faces.append([v1, v3, v4, v2])
        
        # Update mesh
        mesh.from_pydata(verts, [], faces)
        mesh.update()
        
        # Add material with Art Deco styling
        mat = bpy.data.materials.new(name="ArtDecoFanMaterial")
        mat.use_nodes = True
        
        # Configure material nodes for metallic Art Deco look
        bsdf = mat.node_tree.nodes["Principled BSDF"]
        bsdf.inputs["Base Color"].default_value = (0.8, 0.6, 0.2, 1.0)  # Gold color
        bsdf.inputs["Metallic"].default_value = 0.9
        bsdf.inputs["Roughness"].default_value = 0.2
        
        # Assign material to object
        obj.data.materials.append(mat)
        
        # Add subdivision surface modifier for smooth curves
        modifier = obj.modifiers.new(name="Subdivision", type='SUBSURF')
        modifier.levels = 2
        modifier.render_levels = 2
        
        # Scale object to match specified dimensions
        obj.scale = (1, 1, 1)
        
        # Make object active and select it
        bpy.context.view_layer.objects.active = obj
        obj.select_set(True)
        
        return obj

    def show(self):
        """
        Display the fanpattern pattern as a 2D visualization using matplotlib.

        This method creates a 2D representation of the Art Deco motif suitable
        for preview, documentation, or 2D applications. The visualization will
        show the characteristic radiating segments, curved arcs, semicircular arrangements that define this pattern.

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
        from matplotlib.patches import Wedge, PathPatch
        from matplotlib.path import Path
        
        # Create figure and axis
        fig, ax = plt.subplots(1, 1, figsize=(10, 8))
        
        # Set up the axis
        ax.set_xlim(-self.width/2 - 1, self.width/2 + 1)
        ax.set_ylim(-1, self.height/2 + 1)
        ax.set_aspect('equal')
        ax.axis('off')
        
        # Art Deco color scheme
        primary_color = '#D4AF37'  # Gold
        secondary_color = '#1C1C1C'  # Black
        accent_color = '#8B4513'    # Saddle brown
        
        # Calculate fan parameters
        radius = min(self.width, self.height) / 2
        angle_step = 180 / (self.segments - 1)  # Fan spans 180 degrees
        
        # Draw fan segments with curved edges
        for i in range(self.segments):
            start_angle = i * angle_step
            end_angle = start_angle + angle_step if i < self.segments - 1 else 180
            
            # Create curved fan blade using Path
            n_points = 50
            inner_radius = 0
            
            # Create points for the curved fan blade
            theta1 = np.radians(start_angle)
            theta2 = np.radians(end_angle)
            
            # Outer arc points
            outer_angles = np.linspace(theta1, theta2, n_points//2)
            outer_x = radius * np.cos(outer_angles)
            outer_y = radius * np.sin(outer_angles)
            
            # Apply curve to create Art Deco fan blade shape
            for j in range(len(outer_x)):
                t = j / (len(outer_x) - 1)
                curve_factor = 1.0 - (t * 0.15 * np.sin(np.pi * t))  # Subtle curve
                outer_x[j] *= curve_factor
                outer_y[j] *= curve_factor
            
            # Create path for the fan segment
            verts = [(0, 0)]  # Start at center
            
            # Add outer arc
            for j in range(len(outer_x)):
                verts.append((outer_x[j], outer_y[j]))
            
            # Close the path back to center
            verts.append((0, 0))
            
            # Create path codes
            codes = [Path.MOVETO]
            codes.extend([Path.LINETO] * (len(verts) - 2))
            codes.append(Path.CLOSEPOLY)
            
            # Create the path
            path = Path(verts, codes)
            
            # Alternate colors for Art Deco effect
            if i % 2 == 0:
                face_color = primary_color
                edge_color = secondary_color
            else:
                face_color = accent_color
                edge_color = secondary_color
            
            # Create and add the patch
            patch = PathPatch(path, facecolor=face_color, edgecolor=edge_color, 
                            linewidth=2, alpha=0.9)
            ax.add_patch(patch)
        
        # Add decorative elements
        # Central ornament
        center_circle = plt.Circle((0, 0), radius * 0.1, 
                                 facecolor=secondary_color, 
                                 edgecolor=primary_color, 
                                 linewidth=3, zorder=10)
        ax.add_patch(center_circle)
        
        # Add radiating lines for extra Art Deco detail
        for i in range(self.segments):
            angle = np.radians(i * angle_step)
            x_end = radius * 0.95 * np.cos(angle)
            y_end = radius * 0.95 * np.sin(angle)
            ax.plot([0, x_end], [0, y_end], color=secondary_color, 
                   linewidth=1, alpha=0.5, zorder=5)
        
        # Add outer arc decoration
        arc_angles = np.linspace(0, np.pi, 100)
        arc_x = radius * 1.05 * np.cos(arc_angles)
        arc_y = radius * 1.05 * np.sin(arc_angles)
        ax.plot(arc_x, arc_y, color=secondary_color, linewidth=3)
        
        # Add title
        plt.title('Art Deco Fan Pattern', fontsize=16, fontweight='bold', 
                 fontfamily='serif', pad=20)
        
        # Set background color
        fig.patch.set_facecolor('#F5F5DC')  # Beige background
        ax.set_facecolor('#F5F5DC')
        
        # Show the plot
        plt.tight_layout()
        plt.show()
        
        return fig
