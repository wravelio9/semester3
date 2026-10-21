package Utils;

import java.util.HashMap;
import Model.Book;
import Model.User;
import Model.Order;

public class OrderManagement {

    // Menambahkan order baru
    public static void addOrder(
            HashMap<Integer, Order> orders,
            User user,
            Book book) {

        Integer orderId;

        if (orders.size() == 0) {
            orderId = 1;
        } else {
            Integer[] keys = orders.keySet().toArray(
                    new Integer[orders.size()]
            );

            java.util.Arrays.sort(keys);
            Integer lastId = keys[keys.length - 1];
            orderId = lastId + 1;
        }

        Order order = new Order(orderId, user);
        order.addBook(book);

        orders.put(orderId, order);
    }
    
    public static void setOrder(
    		HashMap<Integer, Order> orders,
    		Order order,
    		User u,
    		Book b) {
    	order.user = u;
    	order.books = b;
    }

    // Mengambil order berdasarkan ID
    public static Order getOrder(
            HashMap<Integer, Order> orders,
            Integer orderId) {

        return orders.get(orderId);
    }

    // Menghapus order berdasarkan ID
    public static void deleteOrder(
            HashMap<Integer, Order> orders,
            Integer orderId) {

        orders.remove(orderId);
    }

    // Menambahkan buku ke order yang sudah ada
    public static void addBookToOrder(
            HashMap<Integer, Order> orders,
            Integer orderId,
            Book book) {

        Order order = orders.get(orderId);

        if (order != null && book != null) {
            order.addBook(book);
        } else {
            System.out.println("Order atau buku tidak ditemukan!");
        }
    }

    // Menghapus buku dari order
    public static void deleteBookFromOrder(
            HashMap<Integer, Order> orders,
            Integer orderId,
            Integer bookId) {

        Order order = orders.get(orderId);

        if (order != null) {
            order.removeBook(bookId);
        } else {
            System.out.println("Order tidak ditemukan!");
        }
    }
}