class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name

    def show_details(self):
        print("\nMember Details")
        print("ID   :", self.member_id)
        print("Name :", self.name)