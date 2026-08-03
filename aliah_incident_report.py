def check_borrowing(lost_id, room_issue, lab_equipment, bullying):
    if incident_type ["lost_id", "room_issue", "lab_equipment", "bullying"]:
        return "lab equipment damage"

    elif age_months >=2:
        return "Ready for adoption"
    else:
        return "Not ready: needs vaccination"
   
dog_list = []
cat_list = []
waiting_for_vaccination = 0

while True:
    pet_input = input("Enter incident type (lost id/room issue/lab equipment/bullying, or 'done' to stop): ").strip().lower()
    Enter_input = input("low/medium/high")
    if pet_input == "done":
        break

    name = input("Enter name").strip()
    Enter_input = int(input("Enter incident description:"))
    Enter_input = input("Is there evidence attached? (Yes/No): ").strip().lower()

    result = check_borrowing(pet_input, age_input, is_vaccinated)

    if result == "STUDENT INCIDENT REPORT MANAGEMENT SYSTEM":
        if input == "Submit a new report":
            input.append(name)
        elif pet_input == " Review all submitted reports ":
            input.append(name)
            print(name + ":ready for adoption")
        elif result ==  "Not ready: needs vaccination":
            waiting_for_vaccination +=1
            print(name + ": Not ready, needs vaccination")
        else:
            print(name + ": Unsupported pet type, not added to any list")
        print()

    print("Dog List:", dog_list)
    print("Cat List", cat_list)