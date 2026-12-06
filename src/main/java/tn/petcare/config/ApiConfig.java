package tn.petcare.config;

import jakarta.ws.rs.ApplicationPath;
import org.glassfish.jersey.server.ResourceConfig;

@ApplicationPath("/api")
public class ApiConfig extends ResourceConfig {
    public ApiConfig() { packages("tn.petcare.rest"); register(JsonConfig.class); }
}
