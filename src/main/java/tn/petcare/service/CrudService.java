package tn.petcare.service;

import tn.petcare.dao.CrudDao;
import java.util.List;

public class CrudService<T> {
    private final CrudDao<T> dao;
    public CrudService(Class<T> type) { dao = new CrudDao<>(type); }
    public List<T> findAll() { return dao.findAll(); }
    public T find(Long id) { return dao.find(id); }
    public T save(T entity, Long id) { return dao.save(entity, id); }
    public boolean delete(Long id) { return dao.delete(id); }
}
