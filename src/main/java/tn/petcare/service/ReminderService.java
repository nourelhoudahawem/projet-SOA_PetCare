package tn.petcare.service;

import java.time.LocalDate;

public class ReminderService {
    public LocalDate calculateNextReminder(String vaccinationDate, int validityMonths) {
        if (validityMonths < 1 || validityMonths > 60) throw new IllegalArgumentException("La durée doit être comprise entre 1 et 60 mois.");
        return LocalDate.parse(vaccinationDate).plusMonths(validityMonths);
    }
}
