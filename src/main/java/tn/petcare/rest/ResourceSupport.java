package tn.petcare.rest;

import jakarta.ws.rs.core.Response;
import jakarta.persistence.PersistenceException;
import org.hibernate.exception.ConstraintViolationException;
import tn.petcare.service.CrudService;
import java.util.Map;

abstract class ResourceSupport<T> {
    final CrudService<T> service;
    ResourceSupport(Class<T> type) { service = new CrudService<>(type); }
    Response error(int status, String message) { return Response.status(status).entity(Map.of("error", message)).build(); }
    Response save(T value, Long id) {
        try { return Response.status(id == null ? 201 : 200).entity(service.save(value, id)).build(); }
        catch (RuntimeException ex) { return isConstraint(ex) ? error(409, "Conflit avec une contrainte ou une relation existante.") : error(500, "Erreur interne pendant l'enregistrement."); }
    }
    Response delete(Long id) {
        try { return service.delete(id) ? Response.noContent().build() : error(404, "Ressource introuvable."); }
        catch (RuntimeException ex) { return isConstraint(ex) ? error(409, "Suppression impossible : des données liées existent.") : error(500, "Erreur interne pendant la suppression."); }
    }
    private boolean isConstraint(Throwable error) {
        for (Throwable current=error; current!=null; current=current.getCause()) {
            if (current instanceof ConstraintViolationException) return true;
            if (current instanceof PersistenceException && current.getCause() instanceof java.sql.SQLIntegrityConstraintViolationException) return true;
        }
        return false;
    }
}
