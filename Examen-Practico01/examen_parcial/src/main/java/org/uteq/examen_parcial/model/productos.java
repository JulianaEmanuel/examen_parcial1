package org.uteq.examen_parcial.model;

import jakarta.persistence.Entity;
import jakarta.persistence.Id;
import jakarta.persistence.Table;

@Entity
@Table
public class productos {

    @Id
    private Long id;
    private String nombre;
    private float precio;
    private int stock;

    public void setStock(int stock){
        this.stock = stock;
    }
    public int getStock(){
        return this.stock;
    }

    public void setNombre(String nombre) {
        this.nombre = nombre;
    }
    public String getNombre() {
        return nombre;
    }

    public float getPrecio() {

        return precio;
    }
    public void setPrecio(float precio) {
        this.precio = precio;
    }

    public void setId(Long id) {
        this.id = id;
    }

    public Long getId() {
        return id;
    }
}
