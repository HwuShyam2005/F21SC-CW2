from json_parser import JsonParser
import re
from histogram import Histograms
from reader import Reader
from json import JSONDecodeError
from tkinter import Listbox, END, Frame
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.pyplot as plt


class TaskManager:
    # Initialize JSON parser instance
    json_parser = JsonParser()
    
    # Country to continent mapping dictionary
    cntry_to_cont = {
        'AF':'AS','AX':'EU','AL':'EU','DZ':'AF','AS':'OC','AD':'EU','AO':'AF','AI':'NA','AQ':'AN','AG':'NA','AR':'SA','AM':'AS','AW':'NA','AU':'OC',
        'AT':'EU','AZ':'AS','BS':'NA','BH':'AS','BD':'AS','BB':'NA','BY':'EU','BE':'EU','BZ':'NA','BJ':'AF','BM':'NA','BT':'AS','BO':'SA','BQ':'NA','BA':'EU',
        'BW':'AF','BV':'AN','BR':'SA','IO':'AS','VG':'NA','BN':'AS','BG':'EU','BF':'AF','BI':'AF','KH':'AS','CM':'AF','CA':'NA','CV':'AF','KY':'NA','CF':'AF',
        'TD':'AF','CL':'SA','CN':'AS','CX':'AS','CC':'AS','CO':'SA','KM':'AF','CD':'AF','CG':'AF','CK':'OC','CR':'NA','CI':'AF','HR':'EU','CU':'NA','CW':'NA',
        'CY':'AS','CZ':'EU','DK':'EU','DJ':'AF','DM':'NA','DO':'NA','EC':'SA','EG':'AF','SV':'NA','GQ':'AF','ER':'AF','EE':'EU','ET':'AF','FO':'EU','FK':'SA',
        'FJ':'OC','FI':'EU','FR':'EU','GF':'SA','PF':'OC','TF':'AN','GA':'AF','GM':'AF','GE':'AS','DE':'EU','GH':'AF','GI':'EU','GR':'EU','GL':'NA','GD':'NA',
        'GP':'NA','GU':'OC','GT':'NA','GG':'EU','GN':'AF','GW':'AF','GY':'SA','HT':'NA','HM':'AN','VA':'EU','HN':'NA','HK':'AS','HU':'EU','IS':'EU','IN':'AS',
        'ID':'AS','IR':'AS','IQ':'AS','IE':'EU','IM':'EU','IL':'AS','IT':'EU','JM':'NA','JP':'AS','JE':'EU','JO':'AS','KZ':'AS','KE':'AF','KI':'OC','KP':'AS',
        'KR':'AS','KW':'AS','KG':'AS','LA':'AS','LV':'EU','LB':'AS','LS':'AF','LR':'AF','LY':'AF','LI':'EU','LT':'EU','LU':'EU','MO':'AS','MK':'EU','MG':'AF',
        'MW':'AF','MY':'AS','MV':'AS','ML':'AF','MT':'EU','MH':'OC','MQ':'NA','MR':'AF','MU':'AF','YT':'AF','MX':'NA','FM':'OC','MD':'EU','MC':'EU','MN':'AS',
        'ME':'EU','MS':'NA','MA':'AF','MZ':'AF','MM':'AS','NA':'AF','NR':'OC','NP':'AS','NL':'EU','NC':'OC','NZ':'OC','NI':'NA','NE':'AF','NG':'AF','NU':'OC',
        'NF':'OC','MP':'OC','NO':'EU','OM':'AS','PK':'AS','PW':'OC','PS':'AS','PA':'NA','PG':'OC','PY':'SA','PE':'SA','PH':'AS','PN':'OC','PL':'EU','PT':'EU',
        'PR':'NA','QA':'AS','RE':'AF','RO':'EU','RU':'EU','RW':'AF','BL':'NA','SH':'AF','KN':'NA','LC':'NA','MF':'NA','PM':'NA','VC':'NA','WS':'OC','SM':'EU',
        'ST':'AF','SA':'AS','SN':'AF','RS':'EU','SC':'AF','SL':'AF','SG':'AS','SX':'NA','SK':'EU','SI':'EU','SB':'OC','SO':'AF','ZA':'AF','GS':'AN','SS':'AF',
        'ES':'EU','LK':'AS','SD':'AF','SR':'SA','SJ':'EU','SZ':'AF','SE':'EU','CH':'EU','SY':'AS','TW':'AS','TJ':'AS','TZ':'AF','TH':'AS','TL':'AS','TG':'AF',
        'TK':'OC','TO':'OC','TT':'NA','TN':'AF','TR':'AS','TM':'AS','TC':'NA','TV':'OC','UG':'AF','UA':'EU','AE':'AS','GB':'EU','US':'NA','UM':'OC','VI':'NA',
        'UY':'SA','UZ':'AS','VU':'OC','VE':'SA','VN':'AS','WF':'OC','EH':'AF','YE':'AS','ZM':'AF','ZW':'AF','ZZ':'Unknown','EU':'Unknown'
    }


    # ================================================================
    # SECTION 1: FILE OPERATIONS
    # ================================================================
    
    @staticmethod
    def load_file(file_path):
        # Create reader instance with file path or default
        file_reader = Reader(file_path) if file_path else Reader("issuu_cw2.json")
        
        # Read and parse file line by line
        while True:
            try:
                # Add each line to parser
                TaskManager.json_parser.add(file_reader.read_line())
            except JSONDecodeError:
                # Print completion message when done
                print("Completed Parsing File")
                break
        
        # Return all parsed data
        return TaskManager.json_parser.get_all()


    # ================================================================
    # SECTION 2: DATA RETRIEVAL METHODS
    # ================================================================
    
    @staticmethod
    def get_all_users(dataset):
        # Filter out None values and return unique user IDs
        return list({record.get("visitor_uuid") for record in dataset if record.get("visitor_uuid") is not None})


    @staticmethod
    def get_all_documents(dataset):
        # Filter out None values and return unique document IDs
        return list({record.get("subject_doc_id") for record in dataset if record.get("subject_doc_id") is not None})


    @staticmethod
    def get_all_documents_by_user(visitor_id, dataset):
        # Get documents filtered by specific user
        filtered_records = TaskManager.filter_data(dataset, "visitor_uuid", visitor_id)
        return TaskManager.get_all_documents(filtered_records)


    @staticmethod
    def get_all_users_by_doc(document_id, dataset):
        # Get users filtered by specific document
        filtered_records = TaskManager.filter_data(dataset, "subject_doc_id", document_id)
        return TaskManager.get_all_users(filtered_records)


    # ================================================================
    # SECTION 3: FILTERING UTILITIES
    # ================================================================
    
    @staticmethod
    def filter_data(dataset, field_key, field_value):
        # Return records where key matches value
        return [record for record in dataset if record.get(field_key) == field_value]


    @staticmethod
    def inverse_filter_data(dataset, field_key, field_value):
        # Return records where key does not match value
        return [record for record in dataset if record.get(field_key) != field_value]


    # ================================================================
    # SECTION 4: GEOGRAPHICAL ANALYSIS (TASK 2)
    # ================================================================
    
    @staticmethod
    def get_countries(document_id, dataset):
        # Dictionary to store country counts
        country_counts = {}
        
        # Iterate through dataset
        for record in dataset:
            # Check if record belongs to specified document
            if record.get("subject_doc_id") == document_id:
                # Get visitor country
                country_code = record.get("visitor_country")
                
                # Increment count for this country
                country_counts[country_code] = country_counts.get(country_code, 0) + 1
        
        return country_counts


    @staticmethod
    def get_continents(document_id, dataset):
        # Initialize continent counts
        continent_counts = {"AF":0,"EU":0,"OC":0,"NA":0,"SA":0,"AS":0,"AN":0}
        
        # Get country data for document
        country_statistics = TaskManager.get_countries(document_id, dataset)
        
        # Map countries to continents
        for country_code, view_count in country_statistics.items():
            # Get continent code from mapping
            continent_code = TaskManager.cntry_to_cont.get(country_code, "Unknown")
            
            # Add to continent count if valid
            if continent_code in continent_counts:
                continent_counts[continent_code] += view_count
        
        return continent_counts


    # ================================================================
    # SECTION 5: BROWSER ANALYSIS (TASK 3)
    # ================================================================
    
    @staticmethod
    def simple_get_all_browser(dataset):
        # Dictionary to store browser counts
        browser_counts = {}
        
        # Iterate through all records
        for record in dataset:
            # Get user agent string
            user_agent = record.get("visitor_useragent")
            
            if user_agent:
                # Use regex to extract browser name + version
                version_matches = re.findall(r'.+ [0-9]', user_agent)
                
                if version_matches:
                    # Process each match
                    for match in version_matches:
                        # Extract browser name without trailing digit and space
                        browser_identifier = match[:-2]
                        browser_counts[browser_identifier] = browser_counts.get(browser_identifier, 0) + 1
                else:
                    # No version found, use full string
                    browser_counts[user_agent] = browser_counts.get(user_agent, 0) + 1
        
        # Sort by count descending and return top 150
        top_browsers = sorted(browser_counts.items(), key=lambda x: x[1], reverse=True)[:150]
        return dict(top_browsers)


    @staticmethod
    def get_all_browser(dataset):
        # Dictionary to store browser counts
        browser_counts = {}
        
        # Iterate through all records
        for record in dataset:
            # Get user agent string
            user_agent = record.get("visitor_useragent")
            
            if user_agent:
                # Identify browser name
                browser_identifier = TaskManager._identify_browser(user_agent)
                
                # Increment count for this browser
                browser_counts[browser_identifier] = browser_counts.get(browser_identifier, 0) + 1
        
        return browser_counts


    @staticmethod
    def _identify_browser(user_agent):
        # Check for Chrome (but not Chromium)
        if 'Chrome' in user_agent and 'Chromium' not in user_agent:
            return 'Chrome'
        
        # Check for Chromium
        if 'Chromium' in user_agent:
            return 'Chromium'
        
        # Check for Firefox
        if 'Firefox' in user_agent:
            return 'Firefox'
        
        # Check for Safari (but not Chrome-based)
        if 'Safari' in user_agent and 'Chrome' not in user_agent:
            return 'Safari'
        
        # Check for Internet Explorer
        if 'MSIE' in user_agent or 'Trident' in user_agent:
            return 'Internet Explorer'
        
        # Check for Edge
        if 'Edge' in user_agent:
            return 'Edge'
        
        # Check for Opera
        if 'Opera' in user_agent or 'OPR' in user_agent:
            return 'Opera'
        
        # Fallback to Mozilla
        if 'Mozilla' in user_agent:
            return 'Mozilla'
        
        # Unknown browser - extract first word
        return user_agent.split('/')[0] if '/' in user_agent else user_agent.split()[0]


    # ================================================================
    # SECTION 6: READER ANALYSIS (TASK 4)
    # ================================================================
    
    @staticmethod
    def get_top_10(dataset):
        # Get all unique users
        all_users = TaskManager.get_all_users(dataset)
        
        # Initialize read time counts for all users
        readtime_counts = {visitor: 0 for visitor in all_users}
        
        # Accumulate read times for each user
        for record in dataset:
            # Check if record has read time
            if record.get("event_readtime") is not None:
                # Add to user's total read time
                readtime_counts[record["visitor_uuid"]] += record.get("event_readtime")
        
        # Sort by read time descending and return top 10
        sorted_readers = sorted(readtime_counts.items(), key=lambda x: x[1], reverse=True)
        return [reader_id for reader_id, read_time in sorted_readers[:10]]


    # ================================================================
    # SECTION 7: RECOMMENDATION SYSTEM (TASK 5)
    # ================================================================
    
    @staticmethod
    def task5(dataset, document_id, visitor_id, sorting_function=None):
        # Validate document ID exists
        all_documents = TaskManager.get_all_documents(dataset)
        if not document_id or document_id not in all_documents:
            return ["Invalid Document ID"]
        
        # Get all readers of this document
        document_readers = TaskManager.get_all_users_by_doc(document_id, dataset)
        
        # Validate user ID if provided
        if visitor_id and visitor_id not in document_readers:
            return ["Invalid User ID"]
        
        # Calculate related documents
        related_documents = TaskManager._calculate_also_likes(dataset, document_id, visitor_id, document_readers)
        
        # Apply sorting function if provided
        if sorting_function:
            return sorting_function(related_documents)
        
        return related_documents


    @staticmethod
    def _calculate_also_likes(dataset, document_id, visitor_id, document_readers):
        # Dictionary to count document occurrences
        related_documents = {}
        
        # Iterate through each reader
        for reader in document_readers:
            # Skip the specified user if provided
            if visitor_id and reader == visitor_id:
                continue
            
            # Get all documents read by this reader
            reader_documents = TaskManager.get_all_documents_by_user(reader, dataset)
            
            # Count each document
            for doc in reader_documents:
                # Exclude None values and original document
                if doc and doc != document_id:
                    related_documents[doc] = related_documents.get(doc, 0) + 1
        
        return related_documents


    @staticmethod
    def task5_sorted_by_readers(dataset, document_id, visitor_id):
        # Define sorting function for top 10
        def sort_and_limit(documents_dict):
            # Return error messages as-is
            if isinstance(documents_dict, list):
                return documents_dict
            
            # Sort by reader count descending
            sorted_documents = sorted(documents_dict.items(), key=lambda x: x[1], reverse=True)
            
            # Return top 10 document IDs only
            return [doc_id for doc_id, reader_count in sorted_documents[:10]]
        
        # Call task5 with sorting function
        return TaskManager.task5(dataset, document_id, visitor_id, sorting_function=sort_and_limit)


    # ================================================================
    # SECTION 8: TASK EXECUTION ENGINE
    # ================================================================
    
    @staticmethod
    def task_handler(document_id, visitor_id, task_identifier, dataset, gui_instance=None, is_cli_mode=False):
        # Cleanup GUI elements before executing task
        TaskManager._cleanup_gui(gui_instance)
        
        # Route to appropriate task handler
        if task_identifier in ["2a", "2b"]:
            TaskManager._handle_geography_tasks(task_identifier, document_id, dataset, gui_instance, is_cli_mode)
        elif task_identifier in ["3a", "3b"]:
            TaskManager._handle_browser_tasks(task_identifier, dataset, gui_instance, is_cli_mode)
        elif task_identifier == "4":
            TaskManager._handle_top_readers_task(dataset, gui_instance, is_cli_mode)
        elif task_identifier in ["5a", "5b", "5c", "5d"]:
            TaskManager._handle_recommendation_tasks(task_identifier, document_id, visitor_id, dataset, gui_instance, is_cli_mode)
        else:
            TaskManager._handle_invalid_task(gui_instance, is_cli_mode)


    @staticmethod
    def _cleanup_gui(gui_instance):
        # Clean up previous GUI elements if GUI mode
        if not gui_instance:
            return
        
        # Destroy canvas if exists
        if hasattr(gui_instance, "canvas") and gui_instance.canvas:
            gui_instance.canvas.get_tk_widget().destroy()
        
        # Destroy toolbar if exists
        if hasattr(gui_instance, "toolbar") and gui_instance.toolbar:
            gui_instance.toolbar.destroy()
            gui_instance.toolbar = None
        
        # Destroy listbox if exists
        if hasattr(gui_instance, "listbox") and gui_instance.listbox:
            gui_instance.listbox.destroy()
            gui_instance.listbox = None


    @staticmethod
    def _handle_geography_tasks(task_identifier, document_id, dataset, gui_instance, is_cli_mode):
        # Filter data for specific document
        document_data = TaskManager.filter_data(dataset, "subject_doc_id", document_id)
        
        # Get appropriate data based on task
        if task_identifier == "2a":
            statistics_data = TaskManager.get_countries(document_id, document_data)
            chart_title = "Task 2A: Viewers by Country"
        else:
            statistics_data = TaskManager.get_continents(document_id, document_data)
            chart_title = "Task 2B: Viewers by Continent"
        
        # Create and display chart
        chart = Histograms(statistics_data, chart_title, False)
        TaskManager._display_chart(chart, gui_instance, is_cli_mode)


    @staticmethod
    def _handle_browser_tasks(task_identifier, dataset, gui_instance, is_cli_mode):
        # Get browser data based on task
        if task_identifier == "3a":
            browser_data = TaskManager.simple_get_all_browser(dataset)
            chart_title = "Task 3A: Top 150 Browsers"
        else:
            browser_data = TaskManager.get_all_browser(dataset)
            chart_title = "Task 3B: Main Browser Names"
        
        # Create and display chart
        chart = Histograms(browser_data, chart_title, False)
        TaskManager._display_chart(chart, gui_instance, is_cli_mode)


    @staticmethod
    def _handle_top_readers_task(dataset, gui_instance, is_cli_mode):
        # Get top 10 readers
        top_readers = TaskManager.get_top_10(dataset)
        
        # Display based on mode
        TaskManager._display_list(top_readers, gui_instance, is_cli_mode)


    @staticmethod
    def _handle_recommendation_tasks(task_identifier, document_id, visitor_id, dataset, gui_instance, is_cli_mode):
        # Route to specific recommendation task
        if task_identifier == "5a":
            result_data = TaskManager.get_all_users_by_doc(document_id, dataset)
            TaskManager._display_list(result_data, gui_instance, is_cli_mode)
        
        elif task_identifier == "5b":
            result_data = TaskManager.get_all_documents_by_user(visitor_id, dataset)
            TaskManager._display_list(result_data, gui_instance, is_cli_mode)
        
        elif task_identifier == "5c":
            related_docs = TaskManager.task5(dataset, document_id, visitor_id)
            TaskManager._display_also_likes(related_docs, gui_instance, is_cli_mode)
        
        elif task_identifier == "5d":
            top_related = TaskManager.task5_sorted_by_readers(dataset, document_id, visitor_id)
            TaskManager._display_list(top_related, gui_instance, is_cli_mode)


    @staticmethod
    def _handle_invalid_task(gui_instance, is_cli_mode):
        # Display error for invalid task
        if is_cli_mode:
            print("Invalid Task")
        elif gui_instance:
            TaskManager.load_list(gui_instance, ["Invalid Task"])


    @staticmethod
    def _display_chart(chart, gui_instance, is_cli_mode):
        # Display chart based on mode
        if is_cli_mode:
            plt.show()
        elif gui_instance:
            TaskManager.plot_figure_gui(gui_instance, chart)


    @staticmethod
    def _display_list(list_data, gui_instance, is_cli_mode):
        # Display list based on mode
        if is_cli_mode:
            print(list_data)
        elif gui_instance:
            TaskManager.load_list(gui_instance, list_data)


    @staticmethod
    def _display_also_likes(related_docs, gui_instance, is_cli_mode):
        # Display based on mode
        if is_cli_mode:
            # Check if result is dictionary
            if isinstance(related_docs, dict):
                print("Document ID : Reader Count")
                for doc, count in related_docs.items():
                    print(f"{doc} : {count}")
            else:
                print(related_docs)
        elif gui_instance:
            # Format for GUI display
            if isinstance(related_docs, dict):
                display_list = [f"{doc} : {count} readers" for doc, count in related_docs.items()]
                TaskManager.load_list(gui_instance, display_list)
            else:
                TaskManager.load_list(gui_instance, related_docs)


    # ================================================================
    # SECTION 9: GUI RENDERING UTILITIES
    # ================================================================
    
    @staticmethod
    def plot_figure_gui(gui_instance, chart_object):
        # Clear previous widgets in result frame
        for existing_widget in gui_instance.result_frame.winfo_children():
            existing_widget.destroy()
        
        # Create canvas for matplotlib figure
        gui_instance.canvas = FigureCanvasTkAgg(chart_object.figure, gui_instance.result_frame)
        gui_instance.canvas.draw()
        gui_instance.canvas.get_tk_widget().pack(side="left", anchor="nw")
        
        # Create and attach toolbar
        gui_instance.toolbar = NavigationToolbar2Tk(gui_instance.canvas, gui_instance.result_frame)
        gui_instance.toolbar.update()


    @staticmethod
    def load_list(gui_instance, list_data):
        # Clear previous widgets in result frame
        for existing_widget in gui_instance.result_frame.winfo_children():
            existing_widget.destroy()
        
        # Create listbox widget
        gui_instance.listbox = Listbox(gui_instance.result_frame, font=("Courier", 10), width=100)
        gui_instance.listbox.pack(fill="both", expand=True)
        
        # Insert each item into listbox
        for list_item in list_data:
            gui_instance.listbox.insert(END, list_item)
