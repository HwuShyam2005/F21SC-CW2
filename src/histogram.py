import matplotlib.pyplot as plt


class Histograms:
    """
    Histogram visualization wrapper for matplotlib
    Creates bar charts from dictionary data with automatic sizing
    """
    
    # Chart styling constants
    BAR_COLOR = 'skyblue'
    EDGE_COLOR = 'navy'
    GRID_ALPHA = 0.3
    FONT_FAMILY = 'sans-serif'
    
    
    def __init__(self, chart_data, chart_title="Histogram", is_command_line=False):
        # Store chart data and title
        self.chart_data = chart_data
        self.chart_title = chart_title
        self.chart_figure = None
        
        # Handle command line mode
        if is_command_line:
            self._print_data_summary()
            return
        
        # Generate chart figure
        self._generate_chart()
    
    
    def _print_data_summary(self):
        # Print data to console
        print(f"{self.chart_title}: {self.chart_data}")
    
    
    def _generate_chart(self):
        # Validate data before plotting
        if not self._validate_data():
            return
        
        # Extract labels and values
        category_labels = list(self.chart_data.keys())
        category_values = list(self.chart_data.values())
        
        # Calculate chart dimensions
        chart_config = self._calculate_chart_dimensions(len(category_labels))
        
        # Create the figure
        self._create_bar_chart(category_labels, category_values, chart_config)
    
    
    def _validate_data(self):
        # Check if data is valid
        if not self.chart_data or not isinstance(self.chart_data, dict):
            print(f"No valid data to plot for {self.chart_title}")
            return False
        return True
    
    
    def _calculate_chart_dimensions(self, item_count):
        # Dictionary to store chart configuration
        config = {}
        
        # Determine dimensions based on item count
        if item_count > 120:
            # Very large dataset (Task 3a with 150 items)
            config['width'] = 20
            config['height'] = 9
            config['rotation'] = 90
            config['font_size'] = 7
            config['bar_width'] = 0.85
        elif item_count > 80:
            # Large dataset
            config['width'] = 18
            config['height'] = 8
            config['rotation'] = 85
            config['font_size'] = 8
            config['bar_width'] = 0.8
        elif item_count > 50:
            # Medium-large dataset
            config['width'] = 16
            config['height'] = 8
            config['rotation'] = 80
            config['font_size'] = 8
            config['bar_width'] = 0.8
        elif item_count > 20:
            # Medium dataset
            config['width'] = 14
            config['height'] = 7
            config['rotation'] = 75
            config['font_size'] = 9
            config['bar_width'] = 0.8
        elif item_count > 10:
            # Small-medium dataset
            config['width'] = 12
            config['height'] = 7
            config['rotation'] = 60
            config['font_size'] = 10
            config['bar_width'] = 0.8
        else:
            # Small dataset
            config['width'] = 10
            config['height'] = 6
            config['rotation'] = 45
            config['font_size'] = 11
            config['bar_width'] = 0.8
        
        # Store item count for later use
        config['item_count'] = item_count
        
        return config
    
    
    def _create_bar_chart(self, category_labels, category_values, chart_config):
        # Create figure and axis
        self.chart_figure, chart_axis = plt.subplots(
            figsize=(chart_config['width'], chart_config['height']),
            dpi=100
        )
        
        # Generate bar positions
        bar_positions = range(len(category_labels))
        
        # Create bars
        bar_collection = chart_axis.bar(
            bar_positions,
            category_values,
            color=self.BAR_COLOR,
            edgecolor=self.EDGE_COLOR,
            linewidth=0.7,
            width=chart_config['bar_width']
        )
        
        # Configure x-axis
        self._configure_x_axis(chart_axis, bar_positions, category_labels, chart_config)
        
        # Configure y-axis
        self._configure_y_axis(chart_axis)
        
        # Add titles and labels
        self._add_titles_and_labels(chart_axis)
        
        # Add grid
        self._add_grid(chart_axis)
        
        # Add value labels if dataset is small
        if chart_config['item_count'] <= 50:
            self._add_value_labels(chart_axis, bar_collection, chart_config['font_size'])
        
        # Adjust layout
        self._adjust_layout(chart_config['rotation'])
        
        # Set axis limits
        self._set_axis_limits(chart_axis, len(category_labels))
    
    
    def _configure_x_axis(self, chart_axis, positions, labels, config):
        # Set tick positions
        chart_axis.set_xticks(positions)
        
        # Set tick labels with rotation
        chart_axis.set_xticklabels(
            labels,
            rotation=config['rotation'],
            ha='right',
            fontsize=config['font_size'],
            fontfamily=self.FONT_FAMILY
        )
    
    
    def _configure_y_axis(self, chart_axis):
        # Format y-axis tick labels
        chart_axis.tick_params(axis='y', labelsize=11)
        
        # Set y-axis to start at zero
        chart_axis.set_ylim(bottom=0)
    
    
    def _add_titles_and_labels(self, chart_axis):
        # Add chart title
        chart_axis.set_title(
            self.chart_title,
            fontsize=16,
            fontweight='bold',
            pad=20
        )
        
        # Add y-axis label
        chart_axis.set_ylabel(
            "Count / Frequency",
            fontsize=13,
            fontweight='bold'
        )
        
        # Add x-axis label
        chart_axis.set_xlabel(
            "Categories",
            fontsize=13,
            fontweight='bold'
        )
    
    
    def _add_grid(self, chart_axis):
        # Add horizontal grid lines
        chart_axis.grid(
            axis='y',
            alpha=self.GRID_ALPHA,
            linestyle='--',
            linewidth=0.7
        )
        
        # Set grid behind bars
        chart_axis.set_axisbelow(True)
    
    
    def _add_value_labels(self, chart_axis, bar_collection, base_font_size):
        # Add value on top of each bar
        for single_bar in bar_collection:
            # Get bar height
            bar_height = single_bar.get_height()
            
            # Only add label if bar has height
            if bar_height > 0:
                # Calculate label font size
                label_font_size = max(6, base_font_size - 2)
                
                # Add text annotation
                chart_axis.text(
                    single_bar.get_x() + single_bar.get_width() / 2.0,
                    bar_height,
                    f'{int(bar_height)}',
                    ha='center',
                    va='bottom',
                    fontsize=label_font_size,
                    fontweight='bold'
                )
    
    
    def _adjust_layout(self, rotation_angle):
        # Adjust margins based on label rotation
        if rotation_angle >= 85:
            # Very rotated labels need more bottom space
            plt.subplots_adjust(bottom=0.30, left=0.08, right=0.98, top=0.94)
        elif rotation_angle >= 75:
            # Moderately rotated labels
            plt.subplots_adjust(bottom=0.25, left=0.08, right=0.98, top=0.94)
        elif rotation_angle >= 60:
            # Slightly rotated labels
            plt.subplots_adjust(bottom=0.20, left=0.08, right=0.98, top=0.94)
        else:
            # Minimal rotation - use tight layout
            plt.tight_layout()
    
    
    def _set_axis_limits(self, chart_axis, label_count):
        # Set x-axis limits with padding
        chart_axis.set_xlim(-0.5, label_count - 0.5)
