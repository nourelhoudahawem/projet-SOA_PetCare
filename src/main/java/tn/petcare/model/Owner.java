package tn.petcare.model;

import jakarta.persistence.*;
import com.fasterxml.jackson.annotation.JsonIgnore;
import java.util.ArrayList;
import java.util.List;

@Entity @Table(name = "owner")
public class Owner {
    @Id @GeneratedValue(strategy = GenerationType.IDENTITY) private Long id;
    @Column(nullable = false, length = 120) private String name;
    @Column(nullable = false, length = 30) private String phone;
    @Column(nullable = false, unique = true, length = 180) private String email;
    @JsonIgnore @OneToMany(mappedBy = "owner") private List<Animal> animals = new ArrayList<>();
    public Owner() {}
    public Long getId() { return id; } public void setId(Long id) { this.id = id; }
    public String getName() { return name; } public void setName(String name) { this.name = name; }
    public String getPhone() { return phone; } public void setPhone(String phone) { this.phone = phone; }
    public String getEmail() { return email; } public void setEmail(String email) { this.email = email; }
    public List<Animal> getAnimals() { return animals; }
}
