package tn.petcare.rest;

import jakarta.ws.rs.*;
import jakarta.ws.rs.core.MediaType;
import tn.petcare.xml.CatalogService;
import java.util.Map;

@Path("/catalog") @Produces(MediaType.APPLICATION_JSON)
public class CatalogResource {
    private final CatalogService catalog = new CatalogService();
    @GET @Path("/vaccines") public Object vaccines(@QueryParam("species") String species) {
        if (species == null || species.isBlank()) throw new BadRequestException("Paramètre species obligatoire.");
        try { return catalog.vaccinesForSpecies(species); }
        catch (IllegalArgumentException ex) { throw new BadRequestException(ex.getMessage()); }
    }
    @GET @Path("/validate") public Object validate() { return Map.of("valid", catalog.validate(), "schema", "veterinary-catalog.xsd"); }
}
