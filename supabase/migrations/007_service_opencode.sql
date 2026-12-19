-- 19/12/2026 : nouveau service « OpenCode + IA gratuite sur Android » (installation, 5 000 F, le jour même).
-- Promesse honnête : modèles IA gratuits, aucune comparaison avec Claude/Opus.
insert into public.services (id, fam, nom, court, prix, type, unite, delai, q, ordre) values
('opencode','installer','OpenCode + IA gratuite sur Android','Un agent IA qui code, installé sur ton téléphone, avec des IA gratuites parmi les plus puissantes du moment. Sans abonnement.',5000,'fixe',null,'Le jour même','[{"k":"telephone","label":"Modèle de téléphone et version d''Android","ph":"Ex : Redmi Note 13, Android 14"}]',125)
on conflict (id) do nothing;
