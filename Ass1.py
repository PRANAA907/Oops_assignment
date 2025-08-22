// Superclass
class User {
    String name;

    User(String name) {
        this.name = name;
    }

    void displayRole() {
        System.out.println("I am a User.");
    }
}

// Subclass 1
class Admin extends User {
    Admin(String name) {
        super(name);
    }

    @Override
    void displayRole() {
        System.out.println("I am an Admin. My name is " + name);
    }

    void manageSystem() {
        System.out.println(name + " is managing the system.");
    }
}

// Subclass 2
class Guest extends User {
    Guest(String name) {
        super(name);
    }

    @Override
    void displayRole() {
        System.out.println("I am a Guest. My name is " + name);
    }

    void browseContent() {
        System.out.println(name + " is browsing content.");
    }
}

// Main class
public class UpcastingDowncastingDemo {
    public static void main(String[] args) {
        
        // Upcasting: Admin object is referenced by User type
        User u1 = new Admin("Alice");  
        u1.displayRole();   // Calls overridden method (dynamic polymorphism)

        // Upcasting: Guest object is referenced by User type
        User u2 = new Guest("Bob");  
        u2.displayRole();   // Calls overridden method

        System.out.println("\n--- Downcasting ---");

        // Downcasting: Convert User reference back to Admin
        if (u1 instanceof Admin) {
            Admin admin = (Admin) u1;
            admin.manageSystem();
        }

        // Downcasting: Convert User reference back to Guest
        if (u2 instanceof Guest) {
            Guest guest = (Guest) u2;
            guest.browseContent();
        }
    }
}
