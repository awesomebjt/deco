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

