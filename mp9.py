import csv

def csv_reader(filename, salary_limit):
    with open(filename, mode="r") as file:
        reader = csv.DictReader(file)  
        for row in reader:
            if int(row["Salary"]) > salary_limit:
                yield row 


with open("employees.csv", "w", newline="") as file:
    file.write("Name,Salary,Department\n")
    file.write("Alice,60000,IT\n")
    file.write("Bob,45000,HR\n")
    file.write("Charlie,75000,Finance\n")
    file.write("David,40000,Marketing\n")
    file.write("Emma,90000,IT\n")

data_stream = csv_reader("employees.csv", salary_limit=50000)

for record in data_stream:
    print(record)
