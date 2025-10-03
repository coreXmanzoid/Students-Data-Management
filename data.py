import pandas

class DataStudents:
    def __init__(self, name :str, depart :str, cnic :str, email :str) -> None:
        file = pandas.read_csv("./Students Data Project/data.csv")
        name_list = file['Name'].tolist()
        depart_list = file['Department'].tolist()
        cnic_list = file['CNIC'].tolist()
        email_list = file['Email'].tolist()
        
        name_list.append(name)
        depart_list.append(depart)
        cnic_list.append(cnic)
        email_list.append(email)
        
        data_dict = {
            "Name" : name_list,
            "Department" : depart_list,
            "CNIC" : cnic_list,
            "Email" : email_list
        }
        updated_data = pandas.DataFrame(data_dict)
        updated_data.to_csv("./Students Data Project/data.csv")
                    

