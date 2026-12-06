package tn.petcare.dao;

import jakarta.persistence.EntityManager;
import tn.petcare.config.Jpa;
import java.util.List;

public class CrudDao<T> {
    private final Class<T> type;
    public CrudDao(Class<T> type) { this.type = type; }
    public List<T> findAll() {
        try (EntityManager em = Jpa.entityManager()) { return em.createQuery("from " + type.getSimpleName(), type).getResultList(); }
    }
    public T find(Long id) {
        try (EntityManager em = Jpa.entityManager()) { return em.find(type, id); }
    }
    public T save(T entity, Long id) {
        EntityManager em = Jpa.entityManager();
        try {
            em.getTransaction().begin();
            T result;
            if (id == null) { em.persist(entity); result = entity; }
            else result = em.merge(entity);
            em.getTransaction().commit();
            return result;
        } catch (RuntimeException ex) {
            if (em.getTransaction().isActive()) em.getTransaction().rollback();
            throw ex;
        } finally { em.close(); }
    }
    public boolean delete(Long id) {
        EntityManager em = Jpa.entityManager();
        try {
            em.getTransaction().begin();
            T entity = em.find(type, id);
            if (entity == null) { em.getTransaction().rollback(); return false; }
            em.remove(entity); em.getTransaction().commit(); return true;
        } catch (RuntimeException ex) {
            if (em.getTransaction().isActive()) em.getTransaction().rollback();
            throw ex;
        } finally { em.close(); }
    }
}
