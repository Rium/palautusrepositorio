*Minkälaisen ohjetiedoston agentti generoi, ja mitä jouduit korjaamaan?

Ainoa mitä jouduin korjaamaan ohjetiedostoa tehtäessä oli rajoittaa agentin toiminta viikko3/login/ projektiin. Agentti kaivoi ensin tiedot kaikista palautusrepon projekteista vaikka käynnistin VSCoden login kansion sisällä. Ehkä koska käynnistin venvin ylemmällä?

*Noudattiko agentti pyyntöä kirjoittaa testit ennen toteutusta?

Noudatti, tosin koska ei tiennyt minkälaisia error viestejä testit tulevat saamaan testit ovat muotoa "Get Text  body  *=  Password" joka, jos ymmärsin oikein, katsoo vain että saadussa error viestissä on sana Password mukana.

*Kuinka paljon jouduit ohjaamaan agenttia matkan varrella?

En oikeastaan yhtään /initin jälkeen

*Hajosivatko testit, kun rikoit toteutuksen tarkoituksella?

Hajosivat, johtuen siitä että testitapaukset päästivät esim vääränlaisen salasanan läpi welcome sivulle.

*Mitä uutta opit?

.isalpha() on kätevä koodinpätkä, en ole tollaiseen ennen törmännyt