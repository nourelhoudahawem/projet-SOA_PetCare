package tn.petcare.model;

import jakarta.persistence.*;
import com.fasterxml.jackson.annotation.JsonIgnore;
import java.util.ArrayList;
import java.util.List;

@Entity @Table(name = "animal")
public class Animal {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @Column(nullable = false, length = 100) private String name;
    @Column(nullable = false, length = 80) private String species;
    @Column(nullable = false) private int age;
    @ManyToOne(fetch = FetchType.EAGER, optional = false) @JoinColumn(name = "owner_id", nullable = false) private Owner owner;
    @JsonIgnore @OneToMany(mappedBy = "animal") private List<Appointment> appointments = new ArrayList<>();
    @JsonIgnore @OneToMany(mappedBy = "animal") private List<Vaccination> vaccinations = new ArrayList<>();
    public Animal() {}
    public Long getId() { return id; } public void setId(Long id) { this.id = id; }
    public String getName() { return name; } public void setName(String name) { this.name = name; }
    public String getSpecies() { return species; } public void setSpecies(String species) { this.species = species; }
    public int getAge() { return age; } public void setAge(int age) { this.age = age; }
    public Owner getOwner() { return owner; } public void setOwner(Owner owner) { this.owner = owner; }
    public List<Appointment> getAppointments() { return appointments; }
    public List<Vaccination> getVaccinations() { return vaccinations; }
}
