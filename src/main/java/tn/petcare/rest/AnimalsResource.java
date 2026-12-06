package tn.petcare.rest;

import jakarta.ws.rs.*;
import jakarta.ws.rs.core.*;
import jakarta.persistence.EntityManager;
import jakarta.persistence.TypedQuery;
import tn.petcare.config.Jpa;
import tn.petcare.model.*;

@Path("/animals") @Produces(MediaType.APPLICATION_JSON) @Consumes(MediaType.APPLICATION_JSON)
public class AnimalsResource extends ResourceSupport<Animal> {
    public AnimalsResource() { super(Animal.class); }
    @GET public Object all(@QueryParam("ownerId") Long ownerId) {
        if (ownerId == null) return service.findAll();
        try (EntityManager em=Jpa.entityManager()) { TypedQuery<Animal> q=em.createQuery("from Animal a where a.owner.id=:ownerId",Animal.class); q.setParameter("ownerId",ownerId); return q.getResultList(); }
    }
    @GET @Path("{id}") public Response get(@PathParam("id") long id) { Animal a=service.find(id); return a==null?error(404,"Animal introuvable."):Response.ok(a).build(); }
    @POST public Response create(Animal a) { if(!valid(a))return error(400,"name, species, age et owner.id sont obligatoires; age doit être positif."); a.setId(null); if(!attachOwner(a))return error(400,"Propriétaire inexistant."); return save(a,null); }
    @PUT @Path("{id}") public Response update(@PathParam("id") long id, Animal a) { if(service.find(id)==null)return error(404,"Animal introuvable."); if(!valid(a))return error(400,"name, species, age et owner.id sont obligatoires; age doit être positif."); a.setId(id); if(!attachOwner(a))return error(400,"Propriétaire inexistant."); return save(a,id); }
    @DELETE @Path("{id}") public Response deleteById(@PathParam("id") long id) { return delete(id); }
    private boolean valid(Animal a) { return a!=null&&!OwnersResource.blank(a.getName())&&!OwnersResource.blank(a.getSpecies())&&a.getAge()>=0&&a.getOwner()!=null&&a.getOwner().getId()!=null; }
    private boolean attachOwner(Animal a) { try(EntityManager em=Jpa.entityManager()){ Owner o=em.find(Owner.class,a.getOwner().getId()); if(o==null)return false; a.setOwner(o); return true; } }
}
