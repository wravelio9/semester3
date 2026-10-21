package Utils;

import java.util.HashMap;
import Model.Book;
import Model.User;
import Model.Order;

public class DisplayData {

    // Menampilkan seluruh order
    public static void displayOrders(HashMap<Integer, Order> orders) {
        System.out.println("\n=== DAFTAR ORDER ===");

        if (orders.isEmpty()) {
            System.out.println("Belum ada order.");
            return;
        }

        for (Order order : orders.values()) {
            System.out.println("Order ID : " + order.getId());

            User user = order.getUser();
            System.out.println("User ID  : " + user.getId());
            System.out.println("Nama     : " + user.getName());
            System.out.println("Username : " + user.getUsername());
            System.out.println("Email    : " + user.getEmail());

            System.out.println("Daftar Buku:");
            for (Book book : order.getBooks().values()) {
                System.out.println("Book ID      : " + book.getId());
                System.out.println("Judul        : " + book.getTitle());
                System.out.println("Penulis      : " + book.getAuthor());
                System.out.println("Tahun Terbit : " + book.getYearPublished());
            }

            System.out.println("--------------------------");
        }
    }

    // Menampilkan satu order berdasarkan ID
    public static void displayOrderDetail(
            HashMap<Integer, Order> orders, Integer orderId) {

        Order order = orders.get(orderId);

        if (order == null) {
            System.out.println("Order tidak ditemukan!");
            return;
        }

        System.out.println("\n=== DETAIL ORDER ===");
        System.out.println("Order ID : " + order.getId());

        User user = order.getUser();
        System.out.println("User ID  : " + user.getId());
        System.out.println("Nama     : " + user.getName());
        System.out.println("Username : " + user.getUsername());
        System.out.println("Email    : " + user.getEmail());

        System.out.println("Daftar Buku:");
        for (Book book : order.getBooks().values()) {
            System.out.println("Book ID      : " + book.getId());
            System.out.println("Judul        : " + book.getTitle());
            System.out.println("Penulis      : " + book.getAuthor());
            System.out.println("Tahun Terbit : " + book.getYearPublished());
            System.out.println("--------------------------");
        }
    }

    // Menampilkan seluruh buku
    public static void displayBooks(HashMap<Integer, Book> books) {
        System.out.println("\n=== DAFTAR BUKU ===");

        if (books.isEmpty()) {
            System.out.println("Belum ada buku.");
            return;
        }

        for (Book book : books.values()) {
            System.out.println("Book ID      : " + book.getId());
            System.out.println("Judul        : " + book.getTitle());
            System.out.println("Penulis      : " + book.getAuthor());
            System.out.println("Tahun Terbit : " + book.getYearPublished());
            System.out.println("--------------------------");
        }
    }

    // Menampilkan satu buku berdasarkan ID
    public static void displayBookDetail(
            HashMap<Integer, Book> books, Integer bookId) {

        Book book = books.get(bookId);

        if (book == null) {
            System.out.println("Buku tidak ditemukan!");
            return;
        }

        System.out.println("\n=== DETAIL BUKU ===");
        System.out.println("Book ID      : " + book.getId());
        System.out.println("Judul        : " + book.getTitle());
        System.out.println("Penulis      : " + book.getAuthor());
        System.out.println("Tahun Terbit : " + book.getYearPublished());
    }

    // Menampilkan seluruh user
    public static void displayUsers(HashMap<Integer, User> users) {
        System.out.println("\n=== DAFTAR USER ===");

        if (users.isEmpty()) {
            System.out.println("Belum ada user.");
            return;
        }

        for (User user : users.values()) {
            System.out.println("User ID  : " + user.getId());
            System.out.println("Nama     : " + user.getName());
            System.out.println("Username : " + user.getUsername());
            System.out.println("Email    : " + user.getEmail());
            System.out.println("--------------------------");
        }
    }

    // Menampilkan satu user berdasarkan ID
    public static void displayUserDetail(
            HashMap<Integer, User> users, Integer userId) {

        User user = users.get(userId);

        if (user == null) {
            System.out.println("User tidak ditemukan!");
            return;
        }

        System.out.println("\n=== DETAIL USER ===");
        System.out.println("User ID  : " + user.getId());
        System.out.println("Nama     : " + user.getName());
        System.out.println("Username : " + user.getUsername());
        System.out.println("Email    : " + user.getEmail());
    }
}