package tn.petcare.model;

import jakarta.persistence.*;
import java.time.LocalDate;

@Entity @Table(name = "vaccination")
public class Vaccination {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @ManyToOne(fetch = FetchType.EAGER, optional = false) @JoinColumn(name = "animal_id", nullable = false) private Animal animal;
    @Column(name = "vaccine_name", nullable = false, length = 140) private String vaccineName;
    @Column(name = "vaccination_date", nullable = false) private LocalDate vaccinationDate;
    public Vaccination() {}
    public Long getId() { return id; } public void setId(Long id) { this.id = id; }
    public Animal getAnimal() { return animal; } public void setAnimal(Animal animal) { this.animal = animal; }
    public String getVaccineName() { return vaccineName; } public void setVaccineName(String vaccineName) { this.vaccineName = vaccineName; }
    public LocalDate getVaccinationDate() { return vaccinationDate; } public void setVaccinationDate(LocalDate vaccinationDate) { this.vaccinationDate = vaccinationDate; }
}
