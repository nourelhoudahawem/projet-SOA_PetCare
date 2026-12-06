package tn.petcare.soap.client;

import jakarta.xml.ws.BindingProvider;
import tn.petcare.soap.contract.VaccinationService;
import tn.petcare.soap.contract.VaccinationServicePortType;

/** Client demo generated from the packaged VaccinationService WSDL. */
public final class VaccinationClientDemo {
    private VaccinationClientDemo() {}
    public static void main(String[] args) {
        String date = args.length > 0 ? args[0] : "2026-01-10";
        int months = args.length > 1 ? Integer.parseInt(args[1]) : 12;
        String endpoint = System.getenv().getOrDefault("PETCARE_SOAP_URL", "http://localhost:8090/petcare/soap/vaccination");

        VaccinationService service = new VaccinationService();
        VaccinationServicePortType port = service.getVaccinationServicePort();
        ((BindingProvider) port).getRequestContext().put(BindingProvider.ENDPOINT_ADDRESS_PROPERTY, endpoint);
        System.out.println("Prochain rappel : " + port.calculateNextReminder(date, months));
    }
}
