"""
Art Deco FrozenFountain Motif Class

This module contains a class for generating Art Deco frozenfountain patterns
in both 3D (Blender) and 2D (matplotlib) representations.
"""

import bpy
import matplotlib
matplotlib.use('GTK3Agg')  # Use Qt5 backend for interactive display
import matplotlib.pyplot as plt
import numpy as np


class FrozenFountain:
    """
    Art Deco FrozenFountain motif generator.

    This class creates frozenfountain patterns characteristic of the Art Deco 
    design movement of the 1920s and 1930s.
    """

    def __init__(self, width=10, height=10, segments=8):
        """
        Initialize the FrozenFountain motif generator.

        A stylized representation of water in motion, frozen in time through geometric abstraction. This motif features ascending curved and angular elements that suggest flowing water transformed into decorative architectural ornament, popularized by designers like René Lalique.

        The pattern involves curved ascending forms, stepped elements, flowing vertical lines, creating the distinctive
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
        Generate the frozenfountain pattern in a Blender 3D environment.

        This method uses the Blender Python API (bpy) to create 3D geometry
        representing the Art Deco frozenfountain motif. The pattern will be
        constructed using Blender's mesh operations and modifiers.

        The 3D representation will include:
        - Geometric mesh construction using curved ascending forms, stepped elements, flowing vertical lines
        - Appropriate materials and textures for Art Deco styling
        - Proper scaling and positioning in 3D space

        Returns:
            bpy.types.Object: The created Blender mesh object
        """
        # Clear existing mesh objects
        bpy.ops.object.select_all(action='DESELECT')
        
        # Create main collection for the fountain
        collection = bpy.data.collections.new(name="FrozenFountain")
        bpy.context.scene.collection.children.link(collection)
        
        # Calculate dimensions
        stream_width = self.width / (self.segments * 2)
        
        # Create the fountain streams
        fountain_streams = []
        
        for i in range(self.segments):
            # Calculate position for each stream
            x_offset = (i - self.segments/2 + 0.5) * (self.width / self.segments)
            
            # Create ascending curved form for each stream
            # Using bezier curves to create the flowing water effect
            curve_data = bpy.data.curves.new(name=f"FountainStream_{i}", type='CURVE')
            curve_data.dimensions = '3D'
            curve_data.fill_mode = 'FULL'
            curve_data.bevel_depth = stream_width * 0.3
            curve_data.bevel_resolution = 4
            
            # Create spline with control points
            spline = curve_data.splines.new('BEZIER')
            
            # Define control points for the flowing curve
            # Inspired by Lalique's frozen water cascades
            num_points = 5
            spline.bezier_points.add(num_points - 1)
            
            for j, point in enumerate(spline.bezier_points):
                # Create ascending curve with slight S-shape
                t = j / (num_points - 1)
                
                # Base position
                point.co = (
                    x_offset + np.sin(t * np.pi) * stream_width * 0.5,
                    0,
                    t * self.height
                )
                
                # Handle positions for smooth curves
                handle_offset = self.height / (num_points * 2)
                point.handle_left = (
                    point.co[0] - stream_width * 0.2,
                    point.co[1],
                    point.co[2] - handle_offset
                )
                point.handle_right = (
                    point.co[0] + stream_width * 0.2,
                    point.co[1],
                    point.co[2] + handle_offset
                )
                point.handle_left_type = 'ALIGNED'
                point.handle_right_type = 'ALIGNED'
            
            # Create curve object
            curve_obj = bpy.data.objects.new(f"FountainStream_{i}", curve_data)
            collection.objects.link(curve_obj)
            
            # Convert to mesh for further manipulation
            bpy.context.view_layer.objects.active = curve_obj
            curve_obj.select_set(True)
            bpy.ops.object.convert(target='MESH')
            
            fountain_streams.append(curve_obj)
            
            # Add stepped elements along the stream
            step_height = self.height / 8
            for k in range(4):
                step_z = k * step_height * 2 + step_height
                
                # Create stepped platform
                bpy.ops.mesh.primitive_cube_add(
                    size=1,
                    location=(x_offset, 0, step_z)
                )
                step = bpy.context.active_object
                step.name = f"Step_{i}_{k}"
                
                # Scale to create platform shape
                step.scale = (
                    stream_width * 1.5,
                    stream_width * 0.8,
                    step_height * 0.3
                )
                
                # Apply transforms
                bpy.ops.object.transform_apply(scale=True)
                
                # Add to collection
                collection.objects.link(step)
                bpy.context.scene.collection.objects.unlink(step)
        
        # Create vertical accent lines
        for i in range(self.segments * 2):
            x_pos = (i - self.segments + 0.5) * (self.width / (self.segments * 2))
            
            # Create thin vertical element
            bpy.ops.mesh.primitive_cylinder_add(
                vertices=6,
                radius=stream_width * 0.1,
                depth=self.height * 0.8,
                location=(x_pos, stream_width * 2, self.height * 0.4)
            )
            
            accent = bpy.context.active_object
            accent.name = f"VerticalAccent_{i}"
            
            # Add to collection
            collection.objects.link(accent)
            bpy.context.scene.collection.objects.unlink(accent)
        
        # Join all fountain streams into one mesh
        bpy.ops.object.select_all(action='DESELECT')
        for obj in fountain_streams:
            obj.select_set(True)
        
        if fountain_streams:
            bpy.context.view_layer.objects.active = fountain_streams[0]
            bpy.ops.object.join()
            
            # Final fountain object
            fountain = bpy.context.active_object
            fountain.name = "FrozenFountain"
            
            # Add material with Art Deco styling
            mat = bpy.data.materials.new(name="ArtDecoFountain")
            mat.use_nodes = True
            
            # Configure material nodes for metallic/glass effect
            # Reminiscent of Lalique's frosted glass
            nodes = mat.node_tree.nodes
            links = mat.node_tree.links
            
            # Clear default nodes
            nodes.clear()
            
            # Add principled BSDF
            bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
            bsdf.inputs['Base Color'].default_value = (0.85, 0.9, 0.95, 1.0)  # Pale blue-white
            bsdf.inputs['Metallic'].default_value = 0.3
            bsdf.inputs['Roughness'].default_value = 0.2
            bsdf.inputs['Transmission'].default_value = 0.7  # Glass-like quality
            bsdf.inputs['IOR'].default_value = 1.45  # Glass IOR
            
            # Add output node
            output = nodes.new(type='ShaderNodeOutputMaterial')
            links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])
            
            # Apply material
            fountain.data.materials.append(mat)
            
            return fountain
        
        return None

    def show(self):
        """
        Display the frozenfountain pattern as a 2D visualization using matplotlib.

        This method creates a 2D representation of the Art Deco motif suitable
        for preview, documentation, or 2D applications. The visualization will
        show the characteristic curved ascending forms, stepped elements, flowing vertical lines that define this pattern.

        The 2D representation will include:
        - Vector-based drawing of the pattern geometry
        - Appropriate styling with Art Deco color schemes
        - Clear geometric definition of the motif elements
        - Proper aspect ratio and scaling

        Returns:
            matplotlib.figure.Figure: The matplotlib figure containing the pattern
        """
        # Create figure with Art Deco proportions
        fig, ax = plt.subplots(1, 1, figsize=(8, 10))
        
        # Set up the axes
        ax.set_xlim(-self.width/2, self.width/2)
        ax.set_ylim(0, self.height)
        ax.set_aspect('equal')
        
        # Art Deco color palette
        fountain_color = '#4A90A4'  # Steel blue
        accent_color = '#E6D4A7'    # Champagne gold
        step_color = '#2C3E50'      # Dark slate
        background_color = '#F5F5F0' # Off-white
        
        # Set background
        fig.patch.set_facecolor(background_color)
        ax.set_facecolor(background_color)
        
        # Calculate stream parameters
        stream_width = self.width / (self.segments * 2)
        
        # Draw fountain streams
        for i in range(self.segments):
            # Calculate position for each stream
            x_center = (i - self.segments/2 + 0.5) * (self.width / self.segments)
            
            # Create flowing curve using bezier-like path
            num_points = 50
            t = np.linspace(0, 1, num_points)
            
            # Generate S-curve for water flow
            # Inspired by Lalique's fluid forms
            x_curve = x_center + np.sin(t * np.pi) * stream_width * 0.8
            y_curve = t * self.height
            
            # Add slight waviness to suggest water movement
            x_curve += np.sin(t * 8 * np.pi) * stream_width * 0.1
            
            # Draw main fountain stream
            ax.plot(x_curve, y_curve, color=fountain_color, linewidth=3, alpha=0.8)
            
            # Draw parallel streams for depth
            for offset in [-0.3, 0.3]:
                x_offset = x_curve + stream_width * offset
                ax.plot(x_offset, y_curve, color=fountain_color, linewidth=1.5, alpha=0.5)
            
            # Add stepped elements along the stream
            step_height = self.height / 8
            for k in range(4):
                step_y = k * step_height * 2 + step_height
                
                # Find x position at this height
                idx = np.argmin(np.abs(y_curve - step_y))
                step_x = x_curve[idx]
                
                # Draw stepped platform
                platform_width = stream_width * 1.5
                platform_height = step_height * 0.3
                
                # Create rectangle for step
                from matplotlib.patches import Rectangle, FancyBboxPatch
                
                # Draw step with Art Deco styling
                step_rect = FancyBboxPatch(
                    (step_x - platform_width/2, step_y - platform_height/2),
                    platform_width,
                    platform_height,
                    boxstyle="round,pad=0.02",
                    facecolor=step_color,
                    edgecolor=accent_color,
                    linewidth=1.5,
                    alpha=0.9
                )
                ax.add_patch(step_rect)
                
                # Add decorative line on step
                ax.plot([step_x - platform_width/3, step_x + platform_width/3],
                       [step_y, step_y],
                       color=accent_color,
                       linewidth=2,
                       alpha=0.8)
        
        # Draw vertical accent lines
        for i in range(self.segments * 2):
            x_pos = (i - self.segments + 0.5) * (self.width / (self.segments * 2))
            
            # Create gradient effect for vertical lines
            y_start = self.height * 0.1
            y_end = self.height * 0.9
            
            # Draw main vertical line
            ax.plot([x_pos, x_pos], [y_start, y_end], 
                   color=accent_color, 
                   linewidth=1,
                   alpha=0.6,
                   linestyle='-')
            
            # Add small decorative elements at top
            circle_radius = stream_width * 0.15
            circle = plt.Circle((x_pos, y_end), circle_radius, 
                              facecolor=accent_color, 
                              edgecolor='none',
                              alpha=0.8)
            ax.add_patch(circle)
        
        # Add base element
        base_height = self.height * 0.08
        base = FancyBboxPatch(
            (-self.width/2, 0),
            self.width,
            base_height,
            boxstyle="round,pad=0.02",
            facecolor=step_color,
            edgecolor=accent_color,
            linewidth=2
        )
        ax.add_patch(base)
        
        # Add decorative border
        border_inset = self.width * 0.05
        ax.plot([-self.width/2 + border_inset, -self.width/2 + border_inset,
                self.width/2 - border_inset, self.width/2 - border_inset],
               [base_height, self.height - border_inset,
                self.height - border_inset, base_height],
               color=accent_color,
               linewidth=2,
               alpha=0.3)
        
        # Add title with Art Deco font styling
        ax.text(0, self.height * 1.05, 'FROZEN FOUNTAIN',
               fontsize=16,
               fontweight='bold',
               ha='center',
               color=step_color,
               fontfamily='sans-serif')
        
        # Remove axes for clean presentation
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['bottom'].set_visible(False)
        ax.spines['left'].set_visible(False)
        
        plt.tight_layout()
        plt.show()
        
        return fig
