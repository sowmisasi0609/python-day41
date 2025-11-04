def log_reader(filename, keyword):
    with open(filename, "r") as file:
        for line in file:
            if keyword in line:
                yield line.strip()  


with open("server_logs.txt", "w") as file:
    file.write("INFO: Server started successfully\n")
    file.write("ERROR: Database connection failed\n")
    file.write("WARNING: High memory usage detected\n")
    file.write("ERROR: User authentication failed\n")
    file.write("INFO: Request processed successfully\n")


log_gen = log_reader("server_logs.txt", "ERROR")

for error_line in log_gen:
    print(error_line)
