class ChangeDataCapture:
    def __init__(self):
        self.data = {}
        self.log = []

    def insert(self, key, value):
        self.data[key] = value
        self.log.append({'operation': 'insert', 'key': key, 'value': value})

    def update(self, key, value):
        if key in self.data:
            self.data[key] = value
            self.log.append({'operation': 'update', 'key': key, 'value': value})
        else:
            raise KeyError(f'Key {key} not found')

    def delete(self, key):
        if key in self.data:
            del self.data[key]
            self.log.append({'operation': 'delete', 'key': key})
        else:
            raise KeyError(f'Key {key} not found')

    def get_log(self):
        return self.log


class CDCsimulyatsiya:
    def __init__(self):
        self.cdc = ChangeDataCapture()

    def start(self):
        while True:
            print("1. Insert")
            print("2. Update")
            print("3. Delete")
            print("4. Get Log")
            print("5. Exit")
            choice = input("Enter your choice: ")
            if choice == '1':
                key = input("Enter key: ")
                value = input("Enter value: ")
                self.cdc.insert(key, value)
            elif choice == '2':
                key = input("Enter key: ")
                value = input("Enter value: ")
                try:
                    self.cdc.update(key, value)
                except KeyError as e:
                    print(str(e))
            elif choice == '3':
                key = input("Enter key: ")
                try:
                    self.cdc.delete(key)
                except KeyError as e:
                    print(str(e))
            elif choice == '4':
                print(self.cdc.get_log())
            elif choice == '5':
                break
            else:
                print("Invalid choice")

cdc = CDCsimulyatsiya()
cdc.start()