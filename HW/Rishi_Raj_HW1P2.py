class BrowserHistory:
    def __init__(self):
        self.backward_stack = []
        self.forward_stack = []
        self.current_page = "http://homepage.com"

    def visit(self, url):
        # Push the current page to the backward stack
        if self.current_page:
            self.backward_stack.append(self.current_page)
        # Update the current page
        self.current_page = url
        # Clear the forward stack
        self.forward_stack = []
        # Print the current page
        print(self.current_page)

    def back(self):
        if not self.backward_stack:
            print("Ignored")
        else:
            # Push the current page to the forward stack
            self.forward_stack.append(self.current_page)
            # Pop from the backward stack and make it the current page
            self.current_page = self.backward_stack.pop()
            # Print the current page
            print(self.current_page)

    def forward(self):
        if not self.forward_stack:
            print("Ignored")
        else:
            # Push the current page to the backward stack
            self.backward_stack.append(self.current_page)
            # Pop from the forward stack and make it the current page
            self.current_page = self.forward_stack.pop()
            # Print the current page
            print(self.current_page)

def browser_simulation():
    browser = BrowserHistory()

    while True:
        try:
            command = input().strip()
            if command == "QUIT":
                break
            elif command.startswith("VISIT"):
                if len(command.split()) < 2:
                    print("Invalid command: missing URL")
                    continue
                _, url = command.split(maxsplit=1)
                browser.visit(url)
            elif command == "BACK":
                browser.back()
            elif command == "FORWARD":
                browser.forward()
            else:
                print("Invalid command")
        except Exception as e:
            print(f"Error: {str(e)}")

# Example Input Simulation
if __name__ == "__main__":
    browser_simulation()
