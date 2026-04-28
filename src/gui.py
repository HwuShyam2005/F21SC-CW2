from tkinter import *
from tkinter import filedialog
from tkinter.messagebox import showinfo, showerror
from tkinter import ttk
from task_manager import TaskManager
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk


class GUI:
    """
    Graphical User Interface for JSON Data Analysis
    Provides interactive interface for analyzing Issuu document viewing data
    """
    
    # Class constants for styling
    WINDOW_TITLE = "CourseWork 2 JSON Analysis"
    WINDOW_WIDTH = 1400
    WINDOW_HEIGHT = 900
    BG_COLOR = "black"
    BUTTON_COLOR = "grey"
    TEXT_COLOR = "white"
    
    
    def __init__(self, dataset):
        # Store dataset
        self.dataset = dataset
        
        # Initialize window components
        self._initialize_main_window()
        
        # Initialize variables
        self._initialize_variables()
        
        # Create UI components
        self._create_ui_components()
        
        # Configure grid layout
        self._configure_grid_layout()
    
    
    def _initialize_main_window(self):
        # Create main window
        self.main_window = Tk()
        
        # Set window title
        self.main_window.title(self.WINDOW_TITLE)
        
        # Set window background color
        self.main_window.configure(background=self.BG_COLOR)
        
        # Set window size
        self.main_window.geometry(f"{self.WINDOW_WIDTH}x{self.WINDOW_HEIGHT}")
        
        # Allow window resizing
        self.main_window.resizable(True, True)
    
    
    def _initialize_variables(self):
        # String variable for document ID
        self.document_id_var = StringVar()
        
        # String variable for user ID
        self.user_id_var = StringVar()
        
        # String variable for task ID
        self.task_id_var = StringVar()
        
        # Widget references
        self.figure_canvas = None
        self.canvas_toolbar = None
        self.result_listbox = None
        
        # Available task options
        self.available_tasks = ["2a", "2b", "3a", "3b", "4", "5a", "5b", "5c", "5d"]
        
        # User list
        self.user_list = [""]
    
    
    def _create_ui_components(self):
        # Create file selection button
        self._create_file_button()
        
        # Create task selection dropdown
        self._create_task_selector()
        
        # Create document selection dropdown
        self._create_document_selector()
        
        # Create user selection dropdown
        self._create_user_selector()
        
        # Create execution button
        self._create_execute_button()
        
        # Create result display area
        self._create_result_area()
    
    
    def _create_file_button(self):
        # Create button for file selection
        self.file_button = Button(
            self.main_window,
            text="Open File",
            font=("Arial", 14, "bold"),
            command=self._handle_file_selection,
            bg=self.BUTTON_COLOR,
            fg=self.TEXT_COLOR
        )
        
        # Position button in grid
        self.file_button.grid(row=0, column=0, columnspan=2, pady=(10, 10), sticky="ew", padx=10)
    
    
    def _create_task_selector(self):
        # Create label for task selector
        task_label = Label(
            self.main_window,
            text="Task ID",
            font=("Arial", 12, "bold"),
            bg=self.BG_COLOR,
            fg=self.TEXT_COLOR
        )
        task_label.grid(row=1, column=0, sticky=W, padx=10)
        
        # Create combobox for task selection
        self.task_selector = ttk.Combobox(
            self.main_window,
            textvariable=self.task_id_var,
            font=("Arial", 10)
        )
        
        # Set available values
        self.task_selector['values'] = self.available_tasks
        
        # Position in grid
        self.task_selector.grid(row=1, column=1, padx=10, pady=(0, 10), sticky="ew")
        
        # Bind change event
        self.task_id_var.trace("w", callback=self._on_task_change)
    
    
    def _create_document_selector(self):
        # Create label for document selector
        doc_label = Label(
            self.main_window,
            text="Document ID",
            font=("Arial", 12, "bold"),
            bg=self.BG_COLOR,
            fg=self.TEXT_COLOR
        )
        doc_label.grid(row=2, column=0, sticky=W, padx=10)
        
        # Get all documents from dataset
        self.document_list = TaskManager.get_all_documents(self.dataset)
        
        # Create combobox for document selection
        self.document_selector = ttk.Combobox(
            self.main_window,
            textvariable=self.document_id_var,
            width=50,
            font=("Arial", 10)
        )
        
        # Set available values
        self.document_selector['values'] = self.document_list
        
        # Position in grid
        self.document_selector.grid(row=2, column=1, padx=10, pady=(0, 10), sticky="ew")
        
        # Bind change event
        self.document_id_var.trace("w", callback=self._on_document_change)
    
    
    def _create_user_selector(self):
        # Create label for user selector
        user_label = Label(
            self.main_window,
            text="User ID",
            font=("Arial", 12, "bold"),
            bg=self.BG_COLOR,
            fg=self.TEXT_COLOR
        )
        user_label.grid(row=3, column=0, sticky=W, padx=10)
        
        # Create combobox for user selection
        self.user_selector = ttk.Combobox(
            self.main_window,
            textvariable=self.user_id_var,
            font=("Arial", 10)
        )
        
        # Set initial values
        self.user_selector['values'] = self.user_list
        
        # Position in grid
        self.user_selector.grid(row=3, column=1, padx=10, pady=(0, 20), sticky="ew")
    
    
    def _create_execute_button(self):
        # Create button to execute task
        self.execute_button = Button(
            self.main_window,
            text="Go",
            font=("Arial", 14, "bold"),
            command=self._handle_task_execution,
            bg=self.BUTTON_COLOR,
            fg=self.TEXT_COLOR
        )
        
        # Position button in grid
        self.execute_button.grid(row=4, column=0, columnspan=2, pady=(10, 20), sticky="ew", padx=10)
    
    
    def _create_result_area(self):
        # Create frame for displaying results
        self.display_area = Frame(
            self.main_window,
            bg="white",
            bd=0,
            highlightthickness=0
        )
        
        # Position in grid
        self.display_area.grid(row=5, column=0, columnspan=2, sticky="nsew", padx=10, pady=10)
    
    
    def _configure_grid_layout(self):
        # Configure row weight for resizing
        self.main_window.rowconfigure(5, weight=1)
        
        # Configure column weights for resizing
        self.main_window.columnconfigure(0, weight=0)
        self.main_window.columnconfigure(1, weight=1)
    
    
    def _on_task_change(self, *args):
        # Get selected task
        selected_task = self.task_id_var.get()
        
        # Check if task 5b is selected
        if selected_task == "5b":
            # Load all users for task 5b
            self.user_list = TaskManager.get_all_users(self.dataset)
            self.user_selector['values'] = [""] + self.user_list
    
    
    def _on_document_change(self, *args):
        # Get selected document
        selected_document = self.document_id_var.get()
        
        # Get users who viewed this document
        self.user_list = TaskManager.get_all_users_by_doc(selected_document, self.dataset)
        
        # Update user selector
        self.user_selector['values'] = [""] + self.user_list
    
    
    def _handle_file_selection(self):
        # Open file dialog
        selected_file = filedialog.askopenfilename()
        
        try:
            # Load new data file
            self.dataset = TaskManager.load_file(selected_file)
            
            # Update document list
            self.document_list = TaskManager.get_all_documents(self.dataset)
            self.document_selector['values'] = self.document_list
            
            # Show success message
            showinfo("Success", "File loaded successfully!")
        except FileNotFoundError:
            # Show info message if no file selected
            showinfo("No File Provided", "Application will use previous file")
    
    
    def _handle_task_execution(self):
        # Get selected task
        selected_task = self.task_id_var.get()
        
        # Validate task selection
        if selected_task not in self.available_tasks:
            showerror("Input Error", "Please enter a valid task ID")
            return
        
        # Get selected IDs
        selected_document = self.document_id_var.get()
        selected_user = self.user_id_var.get()
        
        # Execute task via TaskManager
        TaskManager.task_handler(
            selected_document,
            selected_user,
            selected_task,
            self.dataset,
            self,
            False
        )
    
    
    def _clear_display_area(self):
        # Remove all widgets from display area
        for existing_widget in self.display_area.winfo_children():
            existing_widget.destroy()
    
    
    def plot_figure_gui(self, chart_object):
        # Clear previous display
        self._clear_display_area()
        
        # Create canvas for matplotlib figure
        self.figure_canvas = FigureCanvasTkAgg(chart_object.figure, self.display_area)
        self.figure_canvas.draw()
        self.figure_canvas.get_tk_widget().pack(side=LEFT, anchor=NW)
        
        # Create toolbar for figure navigation
        self.canvas_toolbar = NavigationToolbar2Tk(self.figure_canvas, self.display_area)
        self.canvas_toolbar.update()
    
    
    def load_list(self, list_items):
        # Clear previous display
        self._clear_display_area()
        
        # Create container frame
        list_container = Frame(self.display_area, bg="white")
        list_container.pack(fill=BOTH, expand=True)
        
        # Create scrollbar
        list_scrollbar = Scrollbar(list_container, orient=VERTICAL)
        list_scrollbar.pack(side=RIGHT, fill=Y)
        
        # Create listbox
        self.result_listbox = Listbox(
            list_container,
            font=("Courier", 10),
            yscrollcommand=list_scrollbar.set,
            bd=1,
            highlightthickness=0
        )
        self.result_listbox.pack(side=LEFT, fill=BOTH, expand=True)
        
        # Configure scrollbar
        list_scrollbar.config(command=self.result_listbox.yview)
        
        # Insert items into listbox
        for item in list_items:
            self.result_listbox.insert(END, item)
    
    
    def run(self):
        # Start main event loop
        self.main_window.mainloop()
