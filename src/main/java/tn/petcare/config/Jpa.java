package tn.petcare.config;

import jakarta.persistence.EntityManager;
import jakarta.persistence.EntityManagerFactory;
import jakarta.persistence.Persistence;
import java.util.Map;

public final class Jpa {
    private static final EntityManagerFactory FACTORY = createFactory();
    private Jpa() {}
    private static EntityManagerFactory createFactory() {
        String url = System.getenv().getOrDefault("PETCARE_DB_URL", "jdbc:mysql://localhost:3306/petcare?serverTimezone=UTC");
        String user = System.getenv().getOrDefault("PETCARE_DB_USER", "root");
        String password = System.getenv().getOrDefault("PETCARE_DB_PASSWORD", "");
        return Persistence.createEntityManagerFactory("petcarePU", Map.of(
                "jakarta.persistence.jdbc.url", url,
                "jakarta.persistence.jdbc.user", user,
                "jakarta.persistence.jdbc.password", password));
    }
    public static EntityManager entityManager() { return FACTORY.createEntityManager(); }
    public static void close() { if (FACTORY.isOpen()) FACTORY.close(); }
}
