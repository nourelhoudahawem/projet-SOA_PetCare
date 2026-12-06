package tn.petcare.rest;

import jakarta.ws.rs.*;
import jakarta.ws.rs.core.*;
import tn.petcare.model.Owner;

@Path("/owners") @Produces(MediaType.APPLICATION_JSON) @Consumes(MediaType.APPLICATION_JSON)
public class OwnersResource extends ResourceSupport<Owner> {
    public OwnersResource() { super(Owner.class); }
    @GET public Object all() { return service.findAll(); }
    @GET @Path("{id}") public Response get(@PathParam("id") long id) { Owner o=service.find(id); return o==null?error(404,"Propriétaire introuvable."):Response.ok(o).build(); }
    @POST public Response create(Owner o) { if (!valid(o)) return error(400,"name, phone et email valides sont obligatoires."); o.setId(null); return save(o,null); }
    @PUT @Path("{id}") public Response update(@PathParam("id") long id, Owner o) { if(service.find(id)==null)return error(404,"Propriétaire introuvable."); if(!valid(o))return error(400,"name, phone et email valides sont obligatoires."); o.setId(id); return save(o,id); }
    @DELETE @Path("{id}") public Response deleteById(@PathParam("id") long id) { return delete(id); }
    static boolean blank(String s) { return s==null||s.isBlank(); }
    private boolean valid(Owner o) { return o!=null&&!blank(o.getName())&&!blank(o.getPhone())&&!blank(o.getEmail())&&o.getEmail().matches("^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$"); }
}
