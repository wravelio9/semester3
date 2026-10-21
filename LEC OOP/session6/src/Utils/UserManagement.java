package Utils;

import java.util.HashMap;
import Model.User;

public class UserManagement {

    // Menambahkan user baru
    public static void addUser(
            HashMap<Integer, User> users,
            String name,
            String username,
            String email) {

        if (users.size() == 0) {
            users.put(1, new User(1, name, username, email));
        } else {
            Integer[] keys = users.keySet().toArray(
                    new Integer[users.size()]
            );

            Integer lastId = keys[keys.length - 1];

            users.put(lastId + 1,
                    new User(lastId + 1, name, username, email));
        }
    }
    
    public static void setUser(
    		HashMap<Integer, User> users,
    		User user,
    		String newName,
    		String newUsername,
    		String newEmail
    		) {
    	user.name = newName;
    	user.username = newUsername;
    	user.email = newEmail;
    }

    // Mengambil user berdasarkan ID
    public static User getUser(
            HashMap<Integer, User> users,
            Integer userId) {

        return users.get(userId);
    }

    // Menghapus user berdasarkan ID
    public static void deleteUser(
            HashMap<Integer, User> users,
            Integer userId) {

        users.remove(userId);
    }
}