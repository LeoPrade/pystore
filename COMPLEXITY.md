# Komplexitätsanalyse: Hash Map vs. Binary Search Tree

## Hash Map

Eine Hash Map erreicht ihre Effizienz durch eine Hash-Funktion, die jeden Key direkt auf einen Index im internen Array abbildet. Dadurch entfällt lineares Suchen vollständig.

**Average Case**

| Operation | Komplexität | Begründung |
|-----------|-------------|------------|
| `get` | O(1) | Hash-Funktion berechnet den Index direkt — kein Suchen |
| `set` | O(1) amortisiert | Direkter Zugriff auf den Bucket; Resizing verdoppelt die Größe und verteilt die Kosten auf viele Operationen |
| `delete` | O(1) | Key wird gehasht, Bucket direkt angesteuert, Eintrag entfernt |

**Worst Case — O(n)**

Der Worst Case tritt auf wenn alle Keys denselben Hash-Wert produzieren. Dann landen alle Einträge in einem einzigen Bucket, und die interne Linked List muss linear durchsucht werden. In der Praxis passiert das bei einer schwachen Hash-Funktion — zum Beispiel wenn nur die Länge des Strings als Hash benutzt wird, landen `"ab"` und `"ba"` am selben Index.

---

## Binary Search Tree

Ein BST nutzt die BST-Eigenschaft — links kleiner, rechts größer — um bei jedem Schritt die Hälfte des verbleibenden Baums auszuschließen. Das führt zu logarithmischer Laufzeit.

**Average Case — O(log n)**

Bei jedem Vergleich wird entweder der linke oder der rechte Teilbaum verworfen. Nach jedem Schritt halbiert sich der Suchraum — ähnlich wie bei Binary Search auf einem sortierten Array. Bei einem balancierten Baum mit n Elementen braucht man maximal log₂(n) Schritte.

**Worst Case — O(n)**

Der Worst Case tritt bei Degeneration auf — wenn Elemente in sortierter Reihenfolge eingefügt werden. Dann hat jeder Node nur ein Kind, der Baum degeneriert zur Linked List, und `search` muss jeden Node besuchen.

```
# Sortierte Eingabe → Degeneration
1 → 2 → 3 → 4 → 5
wird zu:
1
 \
  2
   \
    3
```

---

## Wann welche Datenstruktur?

**Hash Map bevorzugen wenn:**
- Schnelle Key-Value Lookups gebraucht werden und die Reihenfolge keine Rolle spielt. Beispiel: Caching von API-Responses, Database Indexing — der Key ist bekannt, der Value soll sofort abrufbar sein.

**BST bevorzugen wenn:**
- Sortierte Ausgabe wichtig ist oder min/max häufig gebraucht werden. Beispiel: Tree Sort nutzt In-Order Traversal um automatisch sortierte Daten zu erzeugen. Range Queries ("alle Elemente zwischen 10 und 50") sind im BST effizient — in der Hash Map nicht.

---

*Fazit: Hash Map gewinnt bei reinen Lookup-Operationen mit O(1). BST gewinnt wenn Sortierung, Reihenfolge oder Range Queries gebraucht werden — zu einem Preis von O(log n).*