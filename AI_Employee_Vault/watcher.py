import os
import time
import shutil
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

class InboxHandler(FileSystemEventHandler):
    def on_created(self, event):
        if not event.is_directory:
            print(f"New file detected: {event.src_path}")
            # Process the file based on its extension
            _, ext = os.path.splitext(event.src_path)
            
            if ext.lower() in ['.txt', '.md', '.pdf']:
                # For now, just log the action - in a real implementation,
                # this would call your AI processing functions
                self.process_file(event.src_path)
            else:
                print(f"Skipping file with unsupported extension: {ext}")

    def process_file(self, file_path):
        """Process the file and move it to appropriate folder"""
        filename = os.path.basename(file_path)
        
        # Log the action
        log_entry = f"{time.strftime('%Y-%m-%d %H:%M:%S')} - Processed {filename} - Decision: Moved to Needs_Action for human review\n"
        with open("Logs/audit_log.md", "a") as log_file:
            log_file.write(log_entry)
        
        # Move to Needs_Action for human approval
        destination = f"Needs_Action/{filename}"
        shutil.move(file_path, destination)
        print(f"Moved {filename} to Needs_Action folder")

if __name__ == "__main__":
    # Create log file if it doesn't exist
    if not os.path.exists("Logs/audit_log.md"):
        with open("Logs/audit_log.md", "w") as log_file:
            log_file.write("# Audit Log Started: " + time.strftime('%Y-%m-%d %H:%M:%S') + "\n")
    
    event_handler = InboxHandler()
    observer = Observer()
    observer.schedule(event_handler, "Inbox", recursive=False)
    observer.start()

    print("Watcher started. Monitoring Inbox folder for new files...")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        print("\nWatcher stopped.")
    observer.join()