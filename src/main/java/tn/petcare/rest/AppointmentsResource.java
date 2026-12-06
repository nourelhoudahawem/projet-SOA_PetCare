package tn.petcare.rest;

import jakarta.ws.rs.*;
import jakarta.ws.rs.core.*;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import tn.petcare.config.Jpa;
import tn.petcare.model.*;

@Path("/appointments") @Produces(MediaType.APPLICATION_JSON) @Consumes(MediaType.APPLICATION_JSON)
public class AppointmentsResource extends ResourceSupport<Appointment> {
    public AppointmentsResource() { super(Appointment.class); }
    @GET public Object all(@QueryParam("ownerId") Long ownerId) {
        if (ownerId == null) return service.findAll();
        try (EntityManager em=Jpa.entityManager()) { TypedQuery<Appointment> q=em.createQuery("from Appointment a where a.animal.owner.id=:ownerId",Appointment.class); q.setParameter("ownerId",ownerId); return q.getResultList(); }
    }
    @GET @Path("{id}") public Response get(@PathParam("id") long id) { Appointment a=service.find(id); return a==null?error(404,"Rendez-vous introuvable."):Response.ok(a).build(); }
    @POST public Response create(Appointment a) { if(!valid(a))return error(400,"animal.id, appointmentDate et reason sont obligatoires."); a.setId(null); a.setStatus(AppointmentStatus.PENDING); if(!attachAnimal(a))return error(400,"Animal inexistant."); return save(a,null); }
    @PUT @Path("{id}") public Response update(@PathParam("id") long id, Appointment a) { if(service.find(id)==null)return error(404,"Rendez-vous introuvable."); if(!valid(a))return error(400,"animal.id, appointmentDate, reason et status sont obligatoires."); a.setId(id); if(!attachAnimal(a))return error(400,"Animal inexistant."); return save(a,id); }
    @DELETE @Path("{id}") public Response deleteById(@PathParam("id") long id) { return delete(id); }
    private boolean valid(Appointment a) { return a!=null&&a.getAnimal()!=null&&a.getAnimal().getId()!=null&&a.getAppointmentDate()!=null&&!OwnersResource.blank(a.getReason())&&(a.getId()==null||a.getStatus()!=null); }
    private boolean attachAnimal(Appointment a) { try(EntityManager em=Jpa.entityManager()){ Animal animal=em.find(Animal.class,a.getAnimal().getId()); if(animal==null)return false; a.setAnimal(animal); return true; } }
}
