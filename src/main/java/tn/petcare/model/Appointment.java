package tn.petcare.model;

import jakarta.persistence.*;
import java.time.LocalDateTime;

@Entity @Table(name = "appointment")
public class Appointment {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.EAGER, optional = false) @JoinColumn(name = "animal_id", nullable = false) private Animal animal;
    @Column(name = "appointment_date", nullable = false) private LocalDateTime appointmentDate;
    @Column(nullable = false, length = 500) private String reason;
    @Enumerated(EnumType.STRING) @Column(nullable = false, length = 20) private AppointmentStatus status = AppointmentStatus.PENDING;
    public Appointment() {}
    public Long getId() { return id; } public void setId(Long id) { this.id = id; }
    public Animal getAnimal() { return animal; } public void setAnimal(Animal animal) { this.animal = animal; }
    public LocalDateTime getAppointmentDate() { return appointmentDate; } public void setAppointmentDate(LocalDateTime appointmentDate) { this.appointmentDate = appointmentDate; }
    public String getReason() { return reason; } public void setReason(String reason) { this.reason = reason; }
    public AppointmentStatus getStatus() { return status; } public void setStatus(AppointmentStatus status) { this.status = status; }
}
