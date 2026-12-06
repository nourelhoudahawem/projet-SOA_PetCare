package tn.petcare.xml;

import org.w3c.dom.Node;
import org.w3c.dom.NodeList;
import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilderFactory;
import javax.xml.xpath.XPathConstants;
import javax.xml.xpath.XPathFactory;
import javax.xml.validation.SchemaFactory;
import java.io.InputStream;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;

public class CatalogService {
    public List<Map<String, String>> vaccinesForSpecies(String species) {
        if (species == null || !species.matches("[\\p{L} -]{1,40}")) throw new IllegalArgumentException("Espèce invalide.");
        try (InputStream xml = resource("/xml/veterinary-catalog.xml"); InputStream xsd = resource("/xml/veterinary-catalog.xsd")) {
            var schemaFactory = SchemaFactory.newInstance(XMLConstants.W3C_XML_SCHEMA_NS_URI);
            schemaFactory.setProperty(XMLConstants.ACCESS_EXTERNAL_DTD, ""); schemaFactory.setProperty(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
            var schema = schemaFactory.newSchema(new javax.xml.transform.stream.StreamSource(xsd));
            var builder = DocumentBuilderFactory.newInstance(); builder.setNamespaceAware(false); builder.setSchema(schema);
            builder.setFeature("http://apache.org/xml/features/disallow-doctype-decl", true);
            builder.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, ""); builder.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
            var document = builder.newDocumentBuilder().parse(xml);
            var xpath = XPathFactory.newInstance().newXPath();
            var nodes = (NodeList) xpath.evaluate("/catalog/vaccine[species='" + species + "']", document, XPathConstants.NODESET);
            List<Map<String,String>> result = new ArrayList<>();
            for (int i=0; i<nodes.getLength(); i++) {
                Node node = nodes.item(i);
                result.add(Map.of("name", text(node,"name"), "species", text(node,"species"), "validityMonths", text(node,"validityMonths")));
            }
            return result;
        } catch (Exception ex) { throw new IllegalStateException("Le catalogue XML est absent ou invalide.", ex); }
    }
    public boolean validate() { vaccinesForSpecies("Chat"); return true; }
    private static String text(Node parent, String tag) { return ((org.w3c.dom.Element) parent).getElementsByTagName(tag).item(0).getTextContent(); }
    private static InputStream resource(String name) { InputStream in=CatalogService.class.getResourceAsStream(name); if(in==null)throw new IllegalStateException("Fichier introuvable: "+name); return in; }
}
