--
-- PostgreSQL database dump
--

\restrict fjvP6RJ0tfSLKoAyHi6KUmlm9W7HZ4Jlzty8WehRsm09g4kWl7S7PYSvBThpkJe

-- Dumped from database version 18.6
-- Dumped by pg_dump version 18.6

-- Started on 2026-11-10 20:25:29

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET transaction_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- TOC entry 228 (class 1259 OID 16654)
-- Name: accessibility_setting; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.accessibility_setting (
    setting_id bigint NOT NULL,
    student_id bigint NOT NULL,
    text_to_speech boolean DEFAULT false,
    font_size character varying(20) DEFAULT 'medium'::character varying,
    high_contrast boolean DEFAULT false,
    captions_enabled boolean DEFAULT false,
    preferred_language character varying(50) DEFAULT 'ENGLISH'::character varying,
    updated_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.accessibility_setting OWNER TO postgres;

--
-- TOC entry 227 (class 1259 OID 16653)
-- Name: accessibility_setting_setting_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.accessibility_setting ALTER COLUMN setting_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.accessibility_setting_setting_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 230 (class 1259 OID 16675)
-- Name: activities; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.activities (
    activity_id bigint NOT NULL,
    title character varying(150) NOT NULL,
    description text,
    activity_type character varying(50),
    subject character varying(100),
    difficulty_level character varying(30),
    instruction text,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.activities OWNER TO postgres;

--
-- TOC entry 229 (class 1259 OID 16674)
-- Name: activities_activity_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.activities ALTER COLUMN activity_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.activities_activity_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 232 (class 1259 OID 16686)
-- Name: activity_attempts; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.activity_attempts (
    attempt_id bigint NOT NULL,
    student_id bigint NOT NULL,
    activity_id bigint NOT NULL,
    score numeric(5,2),
    time_taken_minutes integer,
    status character varying(30) DEFAULT 'Started'::character varying,
    feedback text,
    attempted_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.activity_attempts OWNER TO postgres;

--
-- TOC entry 231 (class 1259 OID 16685)
-- Name: activity_attempts_attempt_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.activity_attempts ALTER COLUMN attempt_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.activity_attempts_attempt_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 224 (class 1259 OID 16606)
-- Name: caregiver_links; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.caregiver_links (
    link_id bigint NOT NULL,
    caregiver_user_id bigint NOT NULL,
    student_id bigint NOT NULL,
    relationship character varying(50),
    linked_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.caregiver_links OWNER TO postgres;

--
-- TOC entry 223 (class 1259 OID 16605)
-- Name: caregiver_links_link_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.caregiver_links ALTER COLUMN link_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.caregiver_links_link_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 226 (class 1259 OID 16628)
-- Name: learning_profiles; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.learning_profiles (
    profile_id bigint NOT NULL,
    student_id bigint NOT NULL,
    learning_style character varying(50),
    prefereed_content character varying(50),
    difficulty_level character varying(30),
    interest text
);


ALTER TABLE public.learning_profiles OWNER TO postgres;

--
-- TOC entry 225 (class 1259 OID 16627)
-- Name: learning_profiles_profile_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.learning_profiles ALTER COLUMN profile_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.learning_profiles_profile_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 234 (class 1259 OID 16709)
-- Name: recommendations; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.recommendations (
    recommendation_id bigint NOT NULL,
    student_id bigint NOT NULL,
    activity_id bigint,
    recommendation_type character varying(50),
    description text NOT NULL,
    reason text,
    status character varying(30) DEFAULT 'Pending'::character varying,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.recommendations OWNER TO postgres;

--
-- TOC entry 233 (class 1259 OID 16708)
-- Name: recommendations_recommendation_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.recommendations ALTER COLUMN recommendation_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.recommendations_recommendation_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 222 (class 1259 OID 16590)
-- Name: students; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.students (
    student_id bigint NOT NULL,
    user_id bigint NOT NULL,
    age integer,
    grade character varying(30),
    learning_level character varying(50),
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.students OWNER TO postgres;

--
-- TOC entry 221 (class 1259 OID 16589)
-- Name: students_student_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.students ALTER COLUMN student_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.students_student_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 220 (class 1259 OID 16573)
-- Name: users; Type: TABLE; Schema: public; Owner: postgres
--

CREATE TABLE public.users (
    user_id bigint NOT NULL,
    full_name character varying(100) NOT NULL,
    email character varying(150) NOT NULL,
    password_hash text CONSTRAINT users_password_harsh_not_null NOT NULL,
    role character varying(20) NOT NULL,
    created_at timestamp without time zone DEFAULT CURRENT_TIMESTAMP
);


ALTER TABLE public.users OWNER TO postgres;

--
-- TOC entry 219 (class 1259 OID 16572)
-- Name: users_user_id_seq; Type: SEQUENCE; Schema: public; Owner: postgres
--

ALTER TABLE public.users ALTER COLUMN user_id ADD GENERATED ALWAYS AS IDENTITY (
    SEQUENCE NAME public.users_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- TOC entry 5096 (class 0 OID 16654)
-- Dependencies: 228
-- Data for Name: accessibility_setting; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.accessibility_setting (setting_id, student_id, text_to_speech, font_size, high_contrast, captions_enabled, preferred_language, updated_at) FROM stdin;
\.


--
-- TOC entry 5098 (class 0 OID 16675)
-- Dependencies: 230
-- Data for Name: activities; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.activities (activity_id, title, description, activity_type, subject, difficulty_level, instruction, created_at) FROM stdin;
1	Basic Mathematics Quiz	Practice basic mathematics questions	Quiz	Mathematics	Beginner	Solve the questions carefully	2026-11-10 19:42:57.165686
2	Science Learning Video	Learn basic science concepts	Video	Science	Beginner	Watch the video and understand the concepts	2026-11-10 19:42:57.165686
3	English Grammar Practice	Practice basic English grammar	Exercise	English	Intermediate	Complete the grammar exercises	2026-11-10 19:42:57.165686
\.


--
-- TOC entry 5100 (class 0 OID 16686)
-- Dependencies: 232
-- Data for Name: activity_attempts; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.activity_attempts (attempt_id, student_id, activity_id, score, time_taken_minutes, status, feedback, attempted_at) FROM stdin;
\.


--
-- TOC entry 5092 (class 0 OID 16606)
-- Dependencies: 224
-- Data for Name: caregiver_links; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.caregiver_links (link_id, caregiver_user_id, student_id, relationship, linked_at) FROM stdin;
\.


--
-- TOC entry 5094 (class 0 OID 16628)
-- Dependencies: 226
-- Data for Name: learning_profiles; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.learning_profiles (profile_id, student_id, learning_style, prefereed_content, difficulty_level, interest) FROM stdin;
1	1	Visual	Videos and Images	Beginner	Mathematics
\.


--
-- TOC entry 5102 (class 0 OID 16709)
-- Dependencies: 234
-- Data for Name: recommendations; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.recommendations (recommendation_id, student_id, activity_id, recommendation_type, description, reason, status, created_at) FROM stdin;
4	1	1	Practice	Practice basic Mathematics questions	Improve basic Mathematics skills	Pending	2026-11-10 19:48:36.899184
5	1	2	Video	Watch the Science learning video	Improve understanding of Science concepts	Pending	2026-11-10 19:48:36.899184
6	1	3	Exercise	Complete English Grammar exercises	Improve English grammar skills	Pending	2026-11-10 19:48:36.899184
\.


--
-- TOC entry 5090 (class 0 OID 16590)
-- Dependencies: 222
-- Data for Name: students; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.students (student_id, user_id, age, grade, learning_level, created_at) FROM stdin;
1	1	12	Grade 6	Beginner	2026-11-10 09:32:23.433355
\.


--
-- TOC entry 5088 (class 0 OID 16573)
-- Dependencies: 220
-- Data for Name: users; Type: TABLE DATA; Schema: public; Owner: postgres
--

COPY public.users (user_id, full_name, email, password_hash, role, created_at) FROM stdin;
1	Rahul Kumar	rahul@example.com	sample_hash_123	student	2026-11-10 09:27:52.402239
2	Priya Kumar	priya@example.com	sample_hash_456	caregiver	2026-11-10 09:27:52.402239
\.


--
-- TOC entry 5108 (class 0 OID 0)
-- Dependencies: 227
-- Name: accessibility_setting_setting_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.accessibility_setting_setting_id_seq', 1, false);


--
-- TOC entry 5109 (class 0 OID 0)
-- Dependencies: 229
-- Name: activities_activity_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.activities_activity_id_seq', 3, true);


--
-- TOC entry 5110 (class 0 OID 0)
-- Dependencies: 231
-- Name: activity_attempts_attempt_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.activity_attempts_attempt_id_seq', 1, false);


--
-- TOC entry 5111 (class 0 OID 0)
-- Dependencies: 223
-- Name: caregiver_links_link_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.caregiver_links_link_id_seq', 1, false);


--
-- TOC entry 5112 (class 0 OID 0)
-- Dependencies: 225
-- Name: learning_profiles_profile_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.learning_profiles_profile_id_seq', 1, true);


--
-- TOC entry 5113 (class 0 OID 0)
-- Dependencies: 233
-- Name: recommendations_recommendation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.recommendations_recommendation_id_seq', 6, true);


--
-- TOC entry 5114 (class 0 OID 0)
-- Dependencies: 221
-- Name: students_student_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.students_student_id_seq', 1, true);


--
-- TOC entry 5115 (class 0 OID 0)
-- Dependencies: 219
-- Name: users_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: postgres
--

SELECT pg_catalog.setval('public.users_user_id_seq', 2, true);


--
-- TOC entry 4922 (class 2606 OID 16666)
-- Name: accessibility_setting accessibility_setting_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accessibility_setting
    ADD CONSTRAINT accessibility_setting_pkey PRIMARY KEY (setting_id);


--
-- TOC entry 4924 (class 2606 OID 16668)
-- Name: accessibility_setting accessibility_setting_student_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accessibility_setting
    ADD CONSTRAINT accessibility_setting_student_id_key UNIQUE (student_id);


--
-- TOC entry 4926 (class 2606 OID 16684)
-- Name: activities activities_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.activities
    ADD CONSTRAINT activities_pkey PRIMARY KEY (activity_id);


--
-- TOC entry 4928 (class 2606 OID 16697)
-- Name: activity_attempts activity_attempts_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.activity_attempts
    ADD CONSTRAINT activity_attempts_pkey PRIMARY KEY (attempt_id);


--
-- TOC entry 4914 (class 2606 OID 16616)
-- Name: caregiver_links caregiver_links_caregiver_user_id_student_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.caregiver_links
    ADD CONSTRAINT caregiver_links_caregiver_user_id_student_id_key UNIQUE (caregiver_user_id, student_id);


--
-- TOC entry 4916 (class 2606 OID 16614)
-- Name: caregiver_links caregiver_links_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.caregiver_links
    ADD CONSTRAINT caregiver_links_pkey PRIMARY KEY (link_id);


--
-- TOC entry 4918 (class 2606 OID 16636)
-- Name: learning_profiles learning_profiles_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.learning_profiles
    ADD CONSTRAINT learning_profiles_pkey PRIMARY KEY (profile_id);


--
-- TOC entry 4920 (class 2606 OID 16638)
-- Name: learning_profiles learning_profiles_student_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.learning_profiles
    ADD CONSTRAINT learning_profiles_student_id_key UNIQUE (student_id);


--
-- TOC entry 4930 (class 2606 OID 16720)
-- Name: recommendations recommendations_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT recommendations_pkey PRIMARY KEY (recommendation_id);


--
-- TOC entry 4910 (class 2606 OID 16597)
-- Name: students students_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.students
    ADD CONSTRAINT students_pkey PRIMARY KEY (student_id);


--
-- TOC entry 4912 (class 2606 OID 16599)
-- Name: students students_user_id_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.students
    ADD CONSTRAINT students_user_id_key UNIQUE (user_id);


--
-- TOC entry 4906 (class 2606 OID 16587)
-- Name: users users_email_key; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_email_key UNIQUE (email);


--
-- TOC entry 4908 (class 2606 OID 16585)
-- Name: users users_pkey; Type: CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.users
    ADD CONSTRAINT users_pkey PRIMARY KEY (user_id);


--
-- TOC entry 4935 (class 2606 OID 16669)
-- Name: accessibility_setting fk_accessibility_student; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.accessibility_setting
    ADD CONSTRAINT fk_accessibility_student FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4936 (class 2606 OID 16703)
-- Name: activity_attempts fk_attempt_activity; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.activity_attempts
    ADD CONSTRAINT fk_attempt_activity FOREIGN KEY (activity_id) REFERENCES public.activities(activity_id) ON DELETE CASCADE;


--
-- TOC entry 4937 (class 2606 OID 16698)
-- Name: activity_attempts fk_attempt_student; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.activity_attempts
    ADD CONSTRAINT fk_attempt_student FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4932 (class 2606 OID 16617)
-- Name: caregiver_links fk_caregiver_user; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.caregiver_links
    ADD CONSTRAINT fk_caregiver_user FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4933 (class 2606 OID 16622)
-- Name: caregiver_links fk_link_student; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.caregiver_links
    ADD CONSTRAINT fk_link_student FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4934 (class 2606 OID 16639)
-- Name: learning_profiles fk_profile_student; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.learning_profiles
    ADD CONSTRAINT fk_profile_student FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4938 (class 2606 OID 16726)
-- Name: recommendations fk_recommendation_activity; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT fk_recommendation_activity FOREIGN KEY (activity_id) REFERENCES public.activities(activity_id) ON DELETE SET NULL;


--
-- TOC entry 4939 (class 2606 OID 16721)
-- Name: recommendations fk_recommendation_student; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.recommendations
    ADD CONSTRAINT fk_recommendation_student FOREIGN KEY (student_id) REFERENCES public.students(student_id) ON DELETE CASCADE;


--
-- TOC entry 4931 (class 2606 OID 16600)
-- Name: students fk_student_user; Type: FK CONSTRAINT; Schema: public; Owner: postgres
--

ALTER TABLE ONLY public.students
    ADD CONSTRAINT fk_student_user FOREIGN KEY (user_id) REFERENCES public.users(user_id) ON DELETE CASCADE;


-- Completed on 2026-11-10 20:25:29

--
-- PostgreSQL database dump complete
--

\unrestrict fjvP6RJ0tfSLKoAyHi6KUmlm9W7HZ4Jlzty8WehRsm09g4kWl7S7PYSvBThpkJe

