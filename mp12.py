# Mini Project 6: Log File Parser
# ---------------------------------

# Step 1: Create a sample log file
def create_sample_log_file(filename):
    logs = [
        "INFO: System started successfully",
        "WARNING: Disk space running low",
        "ERROR: Failed to connect to database",
        "INFO: User login successful",
        "ERROR: Timeout while processing request",
        "INFO: Backup completed",
        "WARNING: High memory usage detected",
        "INFO: Scheduled task executed",
        "ERROR: File not found",
        "INFO: System shutting down"
    ]
    with open(filename, "w") as file:
        for log in logs:
            file.write(log + "\n")


# Step 2: Define the generator function
def filter_log_entries(filename, keywords=("ERROR", "WARNING")):
    """
    Reads the log file line by line and yields only lines containing specified keywords.
    """
    with open(filename, "r") as file:
        for line in file:
            if any(keyword in line for keyword in keywords):
                yield line.strip()  # Yield relevant lines only


# Step 3: Use the generator
def main():
    log_file = "system_logs.txt"
    create_sample_log_file(log_file)

    print("📄 Filtering log entries containing 'ERROR' or 'WARNING':\n")

    # Use the generator to process log entries lazily
    for entry in filter_log_entries(log_file):
        print(entry)


if __name__ == "__main__":
    main()
