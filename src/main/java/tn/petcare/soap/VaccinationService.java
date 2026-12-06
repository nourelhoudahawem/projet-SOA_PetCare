package tn.petcare.soap;

import jakarta.jws.WebService;
import jakarta.xml.soap.SOAPException;
import jakarta.xml.soap.SOAPFactory;
import jakarta.xml.soap.SOAPFault;
import jakarta.xml.ws.soap.SOAPFaultException;
import tn.petcare.service.ReminderService;
import tn.petcare.soap.contract.VaccinationServicePortType;

@WebService(endpointInterface = "tn.petcare.soap.contract.VaccinationServicePortType",
        serviceName = "VaccinationService", targetNamespace = "http://soap.petcare.tn/",
        portName = "VaccinationServicePort")
public class VaccinationService implements VaccinationServicePortType {
    private final ReminderService reminderService = new ReminderService();
    @Override public String calculateNextReminder(String vaccinationDate, int validityMonths) {
        try {
            return reminderService.calculateNextReminder(vaccinationDate, validityMonths).toString();
        } catch (java.time.DateTimeException | NullPointerException ex) {
            throw fault("La date doit respecter le format ISO yyyy-MM-dd.");
        } catch (IllegalArgumentException ex) {
            throw fault(ex.getMessage());
        }
    }
    private SOAPFaultException fault(String message) {
        try {
            SOAPFault fault = SOAPFactory.newInstance().createFault(message, jakarta.xml.soap.SOAPConstants.SOAP_SENDER_FAULT);
            return new SOAPFaultException(fault);
        } catch (SOAPException ex) { throw new IllegalStateException("Impossible de créer le SOAP Fault", ex); }
    }
}
