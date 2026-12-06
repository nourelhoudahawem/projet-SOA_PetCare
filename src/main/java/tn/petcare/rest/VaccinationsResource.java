package tn.petcare.rest;

import jakarta.ws.rs.*;
import jakarta.ws.rs.core.*;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import tn.petcare.config.Jpa;
import tn.petcare.model.*;

@Path("/vaccinations") @Produces(MediaType.APPLICATION_JSON) @Consumes(MediaType.APPLICATION_JSON)
public class VaccinationsResource extends ResourceSupport<Vaccination> {
    public VaccinationsResource() { super(Vaccination.class); }
    @GET public Object all(@QueryParam("ownerId") Long ownerId) {
        if (ownerId == null) return service.findAll();
        try (EntityManager em=Jpa.entityManager()) { TypedQuery<Vaccination> q=em.createQuery("from Vaccination v where v.animal.owner.id=:ownerId",Vaccination.class); q.setParameter("ownerId",ownerId); return q.getResultList(); }
    }
    @GET @Path("{id}") public Response get(@PathParam("id") long id) { Vaccination v=service.find(id); return v==null?error(404,"Vaccination introuvable."):Response.ok(v).build(); }
    @POST public Response create(Vaccination v) { if(!valid(v))return error(400,"animal.id, vaccineName et vaccinationDate sont obligatoires."); v.setId(null); if(!attachAnimal(v))return error(400,"Animal inexistant."); return save(v,null); }
    @PUT @Path("{id}") public Response update(@PathParam("id") long id, Vaccination v) { if(service.find(id)==null)return error(404,"Vaccination introuvable."); if(!valid(v))return error(400,"animal.id, vaccineName et vaccinationDate sont obligatoires."); v.setId(id); if(!attachAnimal(v))return error(400,"Animal inexistant."); return save(v,id); }
    @DELETE @Path("{id}") public Response deleteById(@PathParam("id") long id) { return delete(id); }
    private boolean valid(Vaccination v) { return v!=null&&v.getAnimal()!=null&&v.getAnimal().getId()!=null&&!OwnersResource.blank(v.getVaccineName())&&v.getVaccinationDate()!=null; }
    private boolean attachAnimal(Vaccination v) { try(EntityManager em=Jpa.entityManager()){ Animal animal=em.find(Animal.class,v.getAnimal().getId()); if(animal==null)return false; v.setAnimal(animal); return true; } }
}
