"""Tests du moteur Physarum : python3 -m unittest test_moteur (depuis ce dossier)."""
import datetime as dt
import unittest

import moteur

D = dt.date.fromisoformat


def config(*tubes, repartition=None):
    return {
        "parametres": {"alpha": 0.1, "gamma": 0.25, "conductance_initiale": 1.0},
        "seuils_par_defaut": {"age_min_jours": 7, "paniers_renfort": 1, "taux_clic_renfort": 0.01,
                              "vues_min_taux": 200, "publications_elagage": 5},
        "repartition": repartition or {"pseudopode": {"plancher": 0.10, "plafond": 0.40, "jugement_jours": 28},
                                       "source": {"plancher": 0.20, "plafond": 0.60, "jugement_jours": 14}},
        "tubes": list(tubes),
    }


def tube(id, groupe="source", debut="2026-11-01"):
    return {"id": id, "nom": id, "groupe": groupe, "debut": debut}


def mesure(date, tube, **v):
    m = {c: 0.0 for c in moteur.COLONNES}
    m.update({k: float(x) for k, x in v.items()})
    m.update(date=D(date), tube=tube)
    return m


class Decisions(unittest.TestCase):
    def test_trop_tot_avant_7_jours(self):
        r = moteur.calculer(config(tube("a", debut="2026-12-03")),
                            [mesure("2026-12-04", "a", publications=9)], D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "trop_tot")

    def test_couper_apres_5_publications_sans_clic(self):
        r = moteur.calculer(config(tube("a")), [mesure("2026-11-10", "a", publications=5, vues=900)],
                            D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "couper")

    def test_pseudopode_reduit_mais_ne_disparait_pas(self):
        r = moteur.calculer(config(tube("p", "pseudopode")),
                            [mesure("2026-11-10", "p", publications=6)], D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "reduire")
        self.assertGreater(r["tubes"][0].part, 0)

    def test_doubler_sur_un_panier(self):
        r = moteur.calculer(config(tube("a")), [mesure("2026-11-20", "a", publications=2, paniers=1)],
                            D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "doubler")

    def test_doubler_sur_taux_de_clic(self):
        r = moteur.calculer(config(tube("a")), [mesure("2026-11-20", "a", vues=1000, clics=12)],
                            D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "doubler")

    def test_tube_sans_date_est_a_lancer(self):
        r = moteur.calculer(config(tube("a", debut=None)), [], D("2026-12-06"))
        self.assertEqual(r["tubes"][0].decision, "a_lancer")
        self.assertEqual(r["tubes"][0].part, 0)

    def test_inscrits_nourrissent_en_pre_ouverture(self):
        c = config(tube("B-x"))
        r = moteur.calculer(c, [mesure("2026-11-10", "B-x", publications=6, inscrits=3)], D("2026-11-20"))
        self.assertEqual(r["tubes"][0].decision, "doubler")

    def test_un_inscrit_empeche_la_coupe(self):
        c = config(tube("B-x"))
        r = moteur.calculer(c, [mesure("2026-11-10", "B-x", publications=6, inscrits=1)], D("2026-11-20"))
        self.assertEqual(r["tubes"][0].decision, "garder")

    def test_boutique_fermee_annoncee(self):
        c = config(tube("B-x"))
        c["boutique_ouverte"] = False
        r = moteur.calculer(c, [], D("2026-11-20"))
        self.assertIn("Boutique fermée", r["actions"][0])
        self.assertIn("Pré-ouverture", moteur.rapport(r))


class Conductance(unittest.TestCase):
    def test_ce_qui_nourrit_grossit_le_reste_s_atrophie(self):
        r = moteur.calculer(config(tube("nourri"), tube("vide")),
                            [mesure("2026-11-20", "nourri", clics=40, ventes=1)], D("2026-12-06"))
        nourri, vide = r["tubes"]
        self.assertGreater(nourri.conductance, 1.0)
        self.assertLess(vide.conductance, 1.0)

    def test_mesures_futures_ignorees(self):
        r = moteur.calculer(config(tube("a")), [mesure("2026-12-20", "a", ventes=3)], D("2026-12-06"))
        self.assertEqual(r["tubes"][0].cumul["ventes"], 0)


class Repartition(unittest.TestCase):
    def test_egale_avant_jugement(self):
        tubes = [tube(x, "pseudopode", "2026-11-26") for x in "abcd"]
        r = moteur.calculer(config(*tubes), [mesure("2026-11-30", "a", ventes=2)], D("2026-12-06"))
        self.assertEqual({round(t.part, 2) for t in r["tubes"]}, {0.25})

    def test_plancher_plafond_et_somme(self):
        tubes = [tube(x, "pseudopode", "2026-10-01") for x in "abcd"]
        r = moteur.calculer(config(*tubes), [mesure("2026-11-30", "a", ventes=5)], D("2026-12-06"))
        parts = {t.id: t.part for t in r["tubes"]}
        self.assertAlmostEqual(sum(parts.values()), 1.0, places=6)
        self.assertAlmostEqual(parts["a"], 0.40, places=6)
        self.assertTrue(all(v >= 0.10 - 1e-9 for v in parts.values()))


class Blob(unittest.TestCase):
    def test_stades(self):
        self.assertEqual(moteur.stade(0), ("Spore", 3))
        self.assertEqual(moteur.stade(69.9), ("Jeune plasmode", 4))
        self.assertEqual(moteur.stade(8000), ("Plasmode", 6))

    def test_toujours_au_moins_une_action(self):
        r = moteur.calculer(config(tube("a")), [], D("2026-12-06"))
        self.assertTrue(r["actions"])

    def test_trop_de_bras(self):
        tubes = [tube(x) for x in "abcd"]
        r = moteur.calculer(config(*tubes), [], D("2026-12-06"))
        self.assertTrue(any("Trop de bras" in a for a in r["actions"]))

    def test_canaux_d_une_source_comptent_pour_un_bras(self):
        tubes = [tube("B-tiktok"), tube("B-insta"), tube("C-whatsapp", debut=None)]
        r = moteur.calculer(config(*tubes), [], D("2026-12-06"))
        self.assertEqual(r["bras_actifs"], ["B"])
        self.assertTrue(any("C-whatsapp" in a for a in r["actions"]))

    def test_prochain_lundi(self):
        self.assertEqual(moteur.prochain_lundi(D("2026-12-06")), D("2026-12-07"))
        self.assertEqual(moteur.prochain_lundi(D("2026-12-07")), D("2026-12-14"))


if __name__ == "__main__":
    unittest.main()
