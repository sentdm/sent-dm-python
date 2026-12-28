# Changelog

## [0.60.0](https://github.com/sentdm/sent-dm-python/compare/v0.59.0...v0.60.0) (2026-12-28)


### ⚠ BREAKING CHANGES

* **api:** templates take and return STL documents and list their versions

### Features

* **api:** sync OpenAPI spec from production ([d144f15](https://github.com/sentdm/sent-dm-python/commit/d144f15bd08ad84a5a50ac5654a1f98ac514b57d))
* **api:** templates take and return STL documents and list their versions ([ef35f19](https://github.com/sentdm/sent-dm-python/commit/ef35f1916edf1f46672c8437d11bc3f9e6f38dd6))

## [0.59.0](https://github.com/sentdm/sent-dm-python/compare/v0.58.0...v0.59.0) (2026-12-25)


### Features

* **api:** messages return scheduled_at and take agent_id, and numbers return sender_id ([e69b92b](https://github.com/sentdm/sent-dm-python/commit/e69b92b1a52876ac4fb280256ae0a2cd6b687ff0))

## [0.58.0](https://github.com/sentdm/sent-dm-python/compare/v0.57.0...v0.58.0) (2026-12-11)


### Features

* **api:** sync OpenAPI spec from production ([0551cc7](https://github.com/sentdm/sent-dm-python/commit/0551cc718e7cf4551285354e230edb551ed58bd9))
* **api:** sync OpenAPI spec from production ([4830aa1](https://github.com/sentdm/sent-dm-python/commit/4830aa1eecf22871852f7f86ad676dfb1454b92c))
* **webhooks:** version 1 webhooks are retired; webhook_version is deprecated and ignored, and sender_profile is no longer returned ([48ce70e](https://github.com/sentdm/sent-dm-python/commit/48ce70e5cae3c76081630bbece4c52a67372fd3d))

## [0.57.0](https://github.com/sentdm/sent-dm-python/compare/v0.56.0...v0.57.0) (2026-11-24)


### ⚠ BREAKING CHANGES

* **api:** markets move to channels.markets and 10DLC numbers to markets.add_numbers

### Features

* **api:** markets move to channels.markets and 10DLC numbers to markets.add_numbers ([2f9b5b9](https://github.com/sentdm/sent-dm-python/commit/2f9b5b925e2cc94b10f27cdb8f3029f7d3d35585))

## [0.56.0](https://github.com/sentdm/sent-dm-python/compare/v0.55.0...v0.56.0) (2026-11-12)


### Features

* **api:** methods for the US 10DLC campaigns, numbers and market compliance ([273a3cd](https://github.com/sentdm/sent-dm-python/commit/273a3cdd68bb36b2b7bee811fded6233653a9391))

## [0.55.0](https://github.com/sentdm/sent-dm-python/compare/v0.54.0...v0.55.0) (2026-11-12)


### ⚠ BREAKING CHANGES

* **api:** sync OpenAPI spec from production

### Features

* **api:** sync OpenAPI spec from production ([a492eb1](https://github.com/sentdm/sent-dm-python/commit/a492eb1a8a57db542be2045ac8a6be27d535cf50))

## [0.54.0](https://github.com/sentdm/sent-dm-python/compare/v0.53.0...v0.54.0) (2026-11-06)


### ⚠ BREAKING CHANGES

* **api:** stable names for shared models; typed methods for sender profiles, channels, compliance requirements and message cancel

### Features

* **api:** stable names for shared models; typed methods for sender profiles, channels, compliance requirements and message cancel ([1be25d7](https://github.com/sentdm/sent-dm-python/commit/1be25d750830758f298dd58ae826948e5e69f853))

## [0.53.0](https://github.com/sentdm/sent-dm-python/compare/v0.52.0...v0.53.0) (2026-11-05)


### Features

* **api:** sync OpenAPI spec from production ([9e3ca79](https://github.com/sentdm/sent-dm-python/commit/9e3ca79c51279129a7d12b671acbd1e1abd40ba4))

## [0.52.0](https://github.com/sentdm/sent-dm-python/compare/v0.51.0...v0.52.0) (2026-11-04)


### Features

* **pagination:** expose page, page_size, total_count and total_pages on every page model ([eb7f6f5](https://github.com/sentdm/sent-dm-python/commit/eb7f6f51c70fec587619da2dd7e5ede2226e7a91))

## [0.51.0](https://github.com/sentdm/sent-dm-python/compare/v0.50.0...v0.51.0) (2026-11-03)


### Features

* **api:** add messages.resend to resend a message on its id ([80368f0](https://github.com/sentdm/sent-dm-python/commit/80368f0dd961ec036591324ee2be23d665d39c8e))

## [0.50.0](https://github.com/sentdm/sent-dm-python/compare/v0.49.1...v0.50.0) (2026-11-03)


### ⚠ BREAKING CHANGES

* require Python 3.10 or later

### Features

* require Python 3.10 or later ([6aaec21](https://github.com/sentdm/sent-dm-python/commit/6aaec216d8f13a9bd7f5de174df1054727ba1698))

## [0.49.1](https://github.com/sentdm/sent-dm-python/compare/v0.49.0...v0.49.1) (2026-10-30)


### Documentation

* **api:** describe the default body type on template bodies ([95e60f3](https://github.com/sentdm/sent-dm-python/commit/95e60f3d976bd7b3ca27f37f095a5d8c1d5ccc0d))

## [0.49.0](https://github.com/sentdm/sent-dm-python/compare/v0.48.0...v0.49.0) (2026-10-30)


### Features

* **api:** sync generated SDKs from the committed spec ([5f13955](https://github.com/sentdm/sent-dm-python/commit/5f139558b459a76d7fd532ab4547461c9b1a280f))
* **ci:** run every SDK on the one-repo topology ([ca4dccc](https://github.com/sentdm/sent-dm-python/commit/ca4dccc12deea022a456736820c559c81c81a068))

## [0.48.0](https://github.com/sentdm/sent-dm-python/compare/v0.47.0...v0.48.0) (2026-10-29)


### Features

* **api:** sync generated SDKs from the committed spec ([5e9253f](https://github.com/sentdm/sent-dm-python/commit/5e9253f731d504d5437c650bc2152eff1d421024))
* **api:** sync generated SDKs from the committed spec ([743d0d8](https://github.com/sentdm/sent-dm-python/commit/743d0d8719df7913bb854c25128ec6b62036940a))


### Chores

* **repo:** add the contributor contract and review rubric ([1e56604](https://github.com/sentdm/sent-dm-python/commit/1e566049b9142d7be4a54173fa568a1376d1f58b))
* **repo:** add the contributor contract and the review workflow ([2dfafb2](https://github.com/sentdm/sent-dm-python/commit/2dfafb2f50d5c672008d3c29956bda5df42db2cb))
* **repo:** rely on the managed Claude Code Review, drop the workflow ([e74bbe5](https://github.com/sentdm/sent-dm-python/commit/e74bbe52a2827f0cf1616b242103e7cdf87416f6))
* **repo:** restore the contributor contract and review rubric ([35946c1](https://github.com/sentdm/sent-dm-python/commit/35946c195c507a70e96a4bf8d1598295c4013e72))
* **repo:** restore the contributor contract and review rubric ([cae8c2d](https://github.com/sentdm/sent-dm-python/commit/cae8c2d584852eaf0c48786925ac72958a90c9e3))

## [0.47.0](https://github.com/sentdm/sent-dm-python/compare/v0.46.0...v0.47.0) (2026-10-28)


### Features

* **api:** add voice agents, the voice catalogue and agent_id ([e8d00cf](https://github.com/sentdm/sent-dm-python/commit/e8d00cfc1204894a2fdaa0bf6b182dccf44bd855))
* **api:** sync generated SDKs from the committed spec ([20a8be5](https://github.com/sentdm/sent-dm-python/commit/20a8be5b06534c7f63f95b2d3bcd31ae582b71ad))
* **api:** sync OpenAPI spec from production ([ad51f64](https://github.com/sentdm/sent-dm-python/commit/ad51f6427c621ce65fe5dea81ed53af2afb8520c))

## [0.46.0](https://github.com/sentdm/sent-dm-python/compare/v0.45.1...v0.46.0) (2026-10-23)


### ⚠ BREAKING CHANGES

* **api:** move calls and voice tokens under the voice resource

### Features

* **api:** move calls and voice tokens under the voice resource ([9995315](https://github.com/sentdm/sent-dm-python/commit/9995315b391575b778c837b09c1bfa802ef102dd))
* **api:** sync generated SDKs from the committed spec ([4786812](https://github.com/sentdm/sent-dm-python/commit/47868126d5a91693c95b23dfe2144fa41e2c94ca))

## [0.45.1](https://github.com/sentdm/sent-dm-python/compare/v0.45.0...v0.45.1) (2026-10-20)


### Chores

* **ci:** merge the seal-back PR directly when auto-merge is refused ([bd1c408](https://github.com/sentdm/sent-dm-python/commit/bd1c40828ffbb0abdc0f8c69f56c793f196eae15))

## [0.45.0](https://github.com/sentdm/sent-dm-python/compare/v0.44.0...v0.45.0) (2026-10-20)


### Features

* **api:** sync generated SDKs from the committed spec ([f3a283b](https://github.com/sentdm/sent-dm-python/commit/f3a283b47482921ae2193bec9f367831ffe0ec9a))
* **api:** sync generated SDKs from the committed spec ([0ccc934](https://github.com/sentdm/sent-dm-python/commit/0ccc9344f17120bd2cf5eb81ef6d8328ffbe79e3))
* **api:** sync OpenAPI spec from production ([5426b69](https://github.com/sentdm/sent-dm-python/commit/5426b69d63475307ec02ad3728491ebc37c437f6))

## [0.44.0](https://github.com/sentdm/sent-dm-python/compare/v0.43.0...v0.44.0) (2026-10-09)


### Features

* **api:** sync generated SDKs from the committed spec ([a8bdd42](https://github.com/sentdm/sent-dm-python/commit/a8bdd422bcc2e1a112580d05c3ea7837e9419798))
* **api:** sync OpenAPI spec from production ([5430e88](https://github.com/sentdm/sent-dm-python/commit/5430e889a7403d795c0d587432a0e595060c4183))

## [0.43.0](https://github.com/sentdm/sent-dm-python/compare/v0.42.0...v0.43.0) (2026-10-06)


### Features

* **api:** sync generated SDKs from the committed spec ([6512272](https://github.com/sentdm/sent-dm-python/commit/65122726c84da481e46397e7349af387432b8927))
* **api:** sync generated SDKs from the committed spec ([6940b44](https://github.com/sentdm/sent-dm-python/commit/6940b44ef144fa4cd14c83ac4a623b26e26f4dae))
* **api:** sync OpenAPI spec from production ([8a76b14](https://github.com/sentdm/sent-dm-python/commit/8a76b1441566f80fa9b0616fdcf77f89c332c2e7))

## [0.42.0](https://github.com/sentdm/sent-dm-python/compare/v0.41.0...v0.42.0) (2026-10-01)


### Features

* **api:** add voice and calls endpoints to the SDKs ([aa82391](https://github.com/sentdm/sent-dm-python/commit/aa82391ace1a43c68175958c22f52b05b3ebd6d8))
* **api:** sync generated SDKs from the committed spec ([1a37cfd](https://github.com/sentdm/sent-dm-python/commit/1a37cfd7b65ae17af122a9e2b31860fa3cc53705))

## [0.41.0](https://github.com/sentdm/sent-dm-python/compare/v0.40.0...v0.41.0) (2026-09-30)


### Features

* **api:** sync OpenAPI spec from production ([bfbf8f3](https://github.com/sentdm/sent-dm-python/commit/bfbf8f3b3e911ca0374555b5e76660deca36680b))

## [0.40.0](https://github.com/sentdm/sent-dm-python/compare/v0.39.0...v0.40.0) (2026-09-30)


### Features

* **api:** sync generated SDKs from the committed spec ([0c1c3a8](https://github.com/sentdm/sent-dm-python/commit/0c1c3a85b000109bed4abb1ca022c6a1c9d91e14))
* **api:** sync OpenAPI spec from production ([bb8362c](https://github.com/sentdm/sent-dm-python/commit/bb8362cdb53ae647460ac2b9fbd75589ad2eb92f))
* **api:** sync OpenAPI spec from production ([fee8d39](https://github.com/sentdm/sent-dm-python/commit/fee8d39a6a7289dc5233de423819892ef2d930c1))

## [0.39.0](https://github.com/sentdm/sent-dm-python/compare/v0.38.0...v0.39.0) (2026-09-18)


### Features

* **api:** sync OpenAPI spec from production ([ec2272b](https://github.com/sentdm/sent-dm-python/commit/ec2272be8d8a34b79d518b51560b95ceda268dd0))

## [0.38.0](https://github.com/sentdm/sent-dm-python/compare/v0.37.0...v0.38.0) (2026-09-10)


### Highlights

The contacts, templates, webhooks, webhook events, conversations, and conversation messages list methods now return a page you can iterate instead of a single response body. Iterate the result and the SDK fetches each page as it goes. This changes those methods' return type, so code that read the response body directly needs to iterate the page, or read its items, instead.

`page` and `page_size` are now optional on those calls. You don't have to pass them to list anything.

### Features

* **api:** configure page_number pagination for the v3 list endpoints ([a5aed1a](https://github.com/sentdm/sent-dm-python/commit/a5aed1a7f415c8c1aa273c2fc872b84b87bb092b))
* **api:** sync generated SDKs from the committed spec ([2fdafb6](https://github.com/sentdm/sent-dm-python/commit/2fdafb69e231f683f38561e1adecdcd5c37e5802))

## [0.37.0](https://github.com/sentdm/sent-dm-python/compare/v0.36.0...v0.37.0) (2026-09-09)


### Highlights

This release is breaking for the webhook endpoints. Webhook responses now use one shared model instead of a separate type per operation: the create, retrieve, update and toggle-status response types are gone, and all four now return the shared webhook API response model (`ApiResponseWebhook`, in this language's casing). If your code references one of the removed types, or its nested data, error or meta members, point it at the shared model. The list, list-event-types, list-events, rotate-secret and test responses are unchanged, because each returns a different envelope.

### Features

* **api:** repoint dangling model refs at current v3 schema names ([f99df44](https://github.com/sentdm/sent-dm-python/commit/f99df4488a15d18f8abcba0c0619d2760eb058ff))

## [0.36.0](https://github.com/sentdm/sent-dm-python/compare/v0.35.0...v0.36.0) (2026-09-06)


### Features

* **api:** sync OpenAPI spec from production ([7d21eca](https://github.com/sentdm/sent-dm-python/commit/7d21ecad32f3087b0360d157b79171412bac2d84))
* **api:** sync OpenAPI spec from production ([c128fe7](https://github.com/sentdm/sent-dm-python/commit/c128fe73e1a64063191a0b4ea97f9a89b1076366))

## [0.35.0](https://github.com/sentdm/sent-dm-python/compare/v0.34.0...v0.35.0) (2026-08-31)


### Features

* **api:** sync OpenAPI spec from production ([3049959](https://github.com/sentdm/sent-dm-python/commit/304995997afa4dc5c2eab284e6a71daf66caa467))
* **api:** sync OpenAPI spec from production ([7157d85](https://github.com/sentdm/sent-dm-python/commit/7157d85809c333f9ef780e4021bc7e470ea7d812))


### Bug Fixes

* sync the package version in uv.lock to 0.34.0 ([c4a4aec](https://github.com/sentdm/sent-dm-python/commit/c4a4aec36608d2743f15fcc2e28e2fbc0d2b7a19))

## [0.34.0](https://github.com/sentdm/sent-dm-python/compare/v0.33.0...v0.34.0) (2026-08-17)


### Highlights

Webhook payloads are now typed. The events Sent POSTs to your endpoint — `MessageEvent`, `InboundMessageEvent` and `TemplateEvent`, each with its own payload type — are generated types you can deserialize into, instead of a shape you had to hand-write from the docs.

The webhook delivery log is typed too. `event_data` on `GET /v3/webhooks/{id}/events` returns the exact envelope that was delivered, and now describes itself as one of those three rather than an opaque object.

Also in this release:

- `csp_id` on the brand object is deprecated and will be removed in a later release. It identifies the Campaign Service Provider that registered the brand, which is Sent, so the value is the same for every account. There is no replacement. Your own TCR identifiers, `tcr_brand_id` and `universal_ein`, are unaffected.
- Corrected descriptions for blocked sends, which now name the cases that gate a send before any delivery attempt: insufficient balance, a template not approved for sending, and free-form content with no open conversation.
- `campaign.volume` documents what an omitted value does. Leave it out and the campaign registers as standard, the higher-fee tier, with no error.

### Features

* **api:** sync OpenAPI spec from production ([6198111](https://github.com/sentdm/sent-dm-python/commit/61981113dc6841ee55ac6ad62454a74604c51a12))
* **api:** sync OpenAPI spec from production ([42c16a3](https://github.com/sentdm/sent-dm-python/commit/42c16a3d8b549f8bdf05f2e7fe4d6807af663f7f))
* **api:** sync OpenAPI spec from production ([d0e7ad8](https://github.com/sentdm/sent-dm-python/commit/d0e7ad81bf921b374678b632346f73d290a7dc1f))
* **sdk:** expose the delivered webhook payloads as models ([d6f5e66](https://github.com/sentdm/sent-dm-python/commit/d6f5e669b5c02cedf5f2bebf5e3852e6f70425e4))


### Chores

* add eager seal-dispatch workflow ([4904ff4](https://github.com/sentdm/sent-dm-python/commit/4904ff460c65d456826422bf8c394281bbfd6279))

## [0.33.0](https://github.com/sentdm/sent-dm-python/compare/v0.32.0...v0.33.0) (2026-08-08)


### Features

* **api:** sync OpenAPI spec from production ([6c5357e](https://github.com/sentdm/sent-dm-python/commit/6c5357e928e1d49a6e35f128b5e4c0c1e1652f32))


### Chores

* mark GitHub Releases as stable releases (prerelease: false) ([0ab99dd](https://github.com/sentdm/sent-dm-python/commit/0ab99dd1740f3795ef2160a31864ca3dc3e6ad73))

## [0.32.0](https://github.com/sentdm/sent-dm-python/compare/v0.31.0...v0.32.0) (2026-07-07)


### Features

* enable release-please releases and back-sync trigger ([bd919ba](https://github.com/sentdm/sent-dm-python/commit/bd919baf5a524a4fae55613331e42f08c8854bc9))
* initial stlc build ([701f641](https://github.com/sentdm/sent-dm-python/commit/701f641249ccd3e14bfbf2296e851d86d52f64f3))


### Chores

* add promote, back-sync, and trunk-lock workflows ([8fbce67](https://github.com/sentdm/sent-dm-python/commit/8fbce677dd2a65001665042371942978c734b3eb))
* add promote, back-sync, and trunk-lock workflows ([cef0317](https://github.com/sentdm/sent-dm-python/commit/cef0317ea4029f570dc3aecfcf590fbc65863643))
* add release back-sync trigger workflow ([1b075ef](https://github.com/sentdm/sent-dm-python/commit/1b075effc5a83b648c0eb57782a723c106ac1017))

## 0.31.0 (2026-07-02)

Full Changelog: [v0.30.0...v0.31.0](https://github.com/sentdm/sent-dm-python/compare/v0.30.0...v0.31.0)

### Features

* **api:** api update ([f35ac56](https://github.com/sentdm/sent-dm-python/commit/f35ac56eda99fd8d4624db0962e33776c35719ed))

## 0.30.0 (2026-06-30)

Full Changelog: [v0.29.1...v0.30.0](https://github.com/sentdm/sent-dm-python/compare/v0.29.1...v0.30.0)

### Features

* **api:** api update ([7c3e73e](https://github.com/sentdm/sent-dm-python/commit/7c3e73e74218fa28df02f7b8837f340d3026967f))
* **api:** api update ([95ca22b](https://github.com/sentdm/sent-dm-python/commit/95ca22b5f4be88c2e6e7d37e594a4a4572127046))

## 0.29.1 (2026-06-18)

Full Changelog: [v0.29.0...v0.29.1](https://github.com/sentdm/sent-dm-python/compare/v0.29.0...v0.29.1)

### Bug Fixes

* **auth:** prioritize first auth header ([acd15d0](https://github.com/sentdm/sent-dm-python/commit/acd15d083217d6d3b11321e6eae2ef9816ff9e08))

## 0.29.0 (2026-05-21)

Full Changelog: [v0.28.0...v0.29.0](https://github.com/sentdm/sent-dm-python/compare/v0.28.0...v0.29.0)

### Features

* **api:** api update ([eb46257](https://github.com/sentdm/sent-dm-python/commit/eb46257aba635ee4dbebd5609f5f606fccf36aab))

## 0.28.0 (2026-05-14)

Full Changelog: [v0.27.0...v0.28.0](https://github.com/sentdm/sent-dm-python/compare/v0.27.0...v0.28.0)

### Features

* **api:** manual updates ([44dfece](https://github.com/sentdm/sent-dm-python/commit/44dfece7b9d0c6f46330218c6f2726aed0ec14b4))

## 0.27.0 (2026-05-14)

Full Changelog: [v0.26.0...v0.27.0](https://github.com/sentdm/sent-dm-python/compare/v0.26.0...v0.27.0)

### Features

* **api:** manual updates ([414a251](https://github.com/sentdm/sent-dm-python/commit/414a251702046d639a60b1a939435c275ffdfa02))

## 0.26.0 (2026-05-14)

Full Changelog: [v0.25.0...v0.26.0](https://github.com/sentdm/sent-dm-python/compare/v0.25.0...v0.26.0)

### Features

* **api:** api update ([7d5b0b4](https://github.com/sentdm/sent-dm-python/commit/7d5b0b48d8bc5743269603ffa0bddec5aa8a8814))

## 0.25.0 (2026-05-12)

Full Changelog: [v0.24.1...v0.25.0](https://github.com/sentdm/sent-dm-python/compare/v0.24.1...v0.25.0)

### Features

* **internal/types:** support eagerly validating pydantic iterators ([fc30982](https://github.com/sentdm/sent-dm-python/commit/fc3098204ea1e0dd896f6934ca989bbd3788c5a7))


### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([7028b0f](https://github.com/sentdm/sent-dm-python/commit/7028b0f391ab1cfdba4e4fef7218461a89c063f3))

## 0.24.1 (2026-05-01)

Full Changelog: [v0.24.0...v0.24.1](https://github.com/sentdm/sent-dm-python/compare/v0.24.0...v0.24.1)

### Chores

* **internal:** reformat pyproject.toml ([c05dfd8](https://github.com/sentdm/sent-dm-python/commit/c05dfd81ffcd0a51a3a7029fe9b649766145a690))

## 0.24.0 (2026-04-29)

Full Changelog: [v0.23.0...v0.24.0](https://github.com/sentdm/sent-dm-python/compare/v0.23.0...v0.24.0)

### Features

* **api:** manual updates ([3e3101a](https://github.com/sentdm/sent-dm-python/commit/3e3101addb74c439380e6e103fb854369f8d3a7f))

## 0.23.0 (2026-04-29)

Full Changelog: [v0.22.0...v0.23.0](https://github.com/sentdm/sent-dm-python/compare/v0.22.0...v0.23.0)

### Features

* **api:** api update ([5efacb8](https://github.com/sentdm/sent-dm-python/commit/5efacb8a7a7bf66d144c7f7e769c80cbe2433ac0))

## 0.22.0 (2026-04-29)

Full Changelog: [v0.21.0...v0.22.0](https://github.com/sentdm/sent-dm-python/compare/v0.21.0...v0.22.0)

### Features

* **api:** manual updates ([062fdc5](https://github.com/sentdm/sent-dm-python/commit/062fdc510ad0b0642aa65e70d5b3d250a7fb9fc5))

## 0.21.0 (2026-04-28)

Full Changelog: [v0.20.1...v0.21.0](https://github.com/sentdm/sent-dm-python/compare/v0.20.1...v0.21.0)

### Features

* support setting headers via env ([bc85855](https://github.com/sentdm/sent-dm-python/commit/bc85855151986fffb1e910e0af7eeea3cd3d9c45))


### Bug Fixes

* use correct field name format for multipart file arrays ([9f24b1c](https://github.com/sentdm/sent-dm-python/commit/9f24b1ce4d230be179264a18dddeef3d1ec1d5db))

## 0.20.1 (2026-04-24)

Full Changelog: [v0.20.0...v0.20.1](https://github.com/sentdm/sent-dm-python/compare/v0.20.0...v0.20.1)

### Chores

* **internal:** more robust bootstrap script ([883c7c3](https://github.com/sentdm/sent-dm-python/commit/883c7c348d20fc0aefa3343de397af1c4e1feb38))

## 0.20.0 (2026-04-21)

Full Changelog: [v0.19.0...v0.20.0](https://github.com/sentdm/sent-dm-python/compare/v0.19.0...v0.20.0)

### Features

* **api:** api update ([3525281](https://github.com/sentdm/sent-dm-python/commit/3525281751a4ae6b2e310ed9cedd6b75c13d6875))

## 0.19.0 (2026-04-20)

Full Changelog: [v0.18.3...v0.19.0](https://github.com/sentdm/sent-dm-python/compare/v0.18.3...v0.19.0)

### Features

* **api:** api update ([0346524](https://github.com/sentdm/sent-dm-python/commit/0346524d6ff95911a85783f0b42e0f626f199e75))

## 0.18.3 (2026-04-20)

Full Changelog: [v0.18.2...v0.18.3](https://github.com/sentdm/sent-dm-python/compare/v0.18.2...v0.18.3)

### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([4ad427a](https://github.com/sentdm/sent-dm-python/commit/4ad427aee061931e2a77ffd9c10daf23e12bc00a))

## 0.18.2 (2026-04-14)

Full Changelog: [v0.18.1...v0.18.2](https://github.com/sentdm/sent-dm-python/compare/v0.18.1...v0.18.2)

### Bug Fixes

* ensure file data are only sent as 1 parameter ([c3cc931](https://github.com/sentdm/sent-dm-python/commit/c3cc93144f58651efa4a00c8f71a2e213846e3ee))

## 0.18.1 (2026-04-10)

Full Changelog: [v0.18.0...v0.18.1](https://github.com/sentdm/sent-dm-python/compare/v0.18.0...v0.18.1)

### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([07fbaff](https://github.com/sentdm/sent-dm-python/commit/07fbaffb0e43549b2f6b754cf91051e96f63f575))

## 0.18.0 (2026-04-07)

Full Changelog: [v0.17.0...v0.18.0](https://github.com/sentdm/sent-dm-python/compare/v0.17.0...v0.18.0)

### Features

* **api:** api update ([41ccd4c](https://github.com/sentdm/sent-dm-python/commit/41ccd4c0aa633eb1d254bf0d8fda3eb14013d657))

## 0.17.0 (2026-03-31)

Full Changelog: [v0.16.0...v0.17.0](https://github.com/sentdm/sent-dm-python/compare/v0.16.0...v0.17.0)

### Features

* **api:** manual updates ([68ae892](https://github.com/sentdm/sent-dm-python/commit/68ae892e39df4a704a64db9687a4ff5f9d2de22f))

## 0.16.0 (2026-03-31)

Full Changelog: [v0.15.0...v0.16.0](https://github.com/sentdm/sent-dm-python/compare/v0.15.0...v0.16.0)

### Features

* **internal:** implement indices array format for query and form serialization ([6d6fb31](https://github.com/sentdm/sent-dm-python/commit/6d6fb31a333ad899c03d4638725454747cd06ed5))

## 0.15.0 (2026-03-25)

Full Changelog: [v0.14.1...v0.15.0](https://github.com/sentdm/sent-dm-python/compare/v0.14.1...v0.15.0)

### Features

* **api:** api update ([1b808cf](https://github.com/sentdm/sent-dm-python/commit/1b808cf0f33936836ad7588857056d95fc18bd79))
* **api:** api update ([93500f0](https://github.com/sentdm/sent-dm-python/commit/93500f067df17cbb5ca0384b4d5a2600f699dfda))


### Bug Fixes

* sanitize endpoint path params ([7931fda](https://github.com/sentdm/sent-dm-python/commit/7931fda88ab2bfb29cf3fd9f0622e2304bccf662))


### Chores

* **ci:** skip lint on metadata-only changes ([e6f221b](https://github.com/sentdm/sent-dm-python/commit/e6f221bd0fbe0a23d661db21eb54356bbb5b2a9e))
* **internal:** update gitignore ([0697f78](https://github.com/sentdm/sent-dm-python/commit/0697f7822f07efe9479e262a4c8e5281f07ff374))

## 0.14.1 (2026-03-17)

Full Changelog: [v0.14.0...v0.14.1](https://github.com/sentdm/sent-dm-python/compare/v0.14.0...v0.14.1)

### Bug Fixes

* **deps:** bump minimum typing-extensions version ([d4c211d](https://github.com/sentdm/sent-dm-python/commit/d4c211d8cbb950971660d7da75c0671918711254))
* **pydantic:** do not pass `by_alias` unless set ([5fbb22c](https://github.com/sentdm/sent-dm-python/commit/5fbb22cab266685972e131cfd3d06a09179c6432))


### Chores

* **internal:** tweak CI branches ([1adc552](https://github.com/sentdm/sent-dm-python/commit/1adc5524f7832b703388c5ad2cd5979c833c057d))

## 0.14.0 (2026-03-16)

Full Changelog: [v0.13.0...v0.14.0](https://github.com/sentdm/sent-dm-python/compare/v0.13.0...v0.14.0)

### Features

* **api:** api update ([22f0812](https://github.com/sentdm/sent-dm-python/commit/22f0812b2c0a238b00b24e591d8b8ec5ccde4eb4))

## 0.13.0 (2026-03-12)

Full Changelog: [v0.12.0...v0.13.0](https://github.com/sentdm/sent-dm-python/compare/v0.12.0...v0.13.0)

### Features

* **api:** manual updates ([fd07a7a](https://github.com/sentdm/sent-dm-python/commit/fd07a7aa83630147e58ddd1bbbc86534aa9a9e6e))

## 0.12.0 (2026-03-12)

Full Changelog: [v0.11.0...v0.12.0](https://github.com/sentdm/sent-dm-python/compare/v0.11.0...v0.12.0)

### Features

* **api:** api update ([42a3b0e](https://github.com/sentdm/sent-dm-python/commit/42a3b0ed01ad9db6bf7d0a899d71831fbfbcd861))
* **api:** manual updates ([e08ed33](https://github.com/sentdm/sent-dm-python/commit/e08ed33e783744f84c88826061b47ccd27fc4324))
* **api:** manual updates ([7c9c66a](https://github.com/sentdm/sent-dm-python/commit/7c9c66ac0bc7944a91e658a311dfd38f70e9adf8))

## 0.11.0 (2026-03-11)

Full Changelog: [v0.10.0...v0.11.0](https://github.com/sentdm/sent-dm-python/compare/v0.10.0...v0.11.0)

### Features

* **api:** manual updates ([138c62e](https://github.com/sentdm/sent-dm-python/commit/138c62e490a20b0876e5a83d08cb05091285a11c))

## 0.10.0 (2026-03-11)

Full Changelog: [v0.9.0...v0.10.0](https://github.com/sentdm/sent-dm-python/compare/v0.9.0...v0.10.0)

### Features

* **api:** manual updates ([139fc97](https://github.com/sentdm/sent-dm-python/commit/139fc970739f191325548cf576906ded780ba10c))

## 0.9.0 (2026-03-11)

Full Changelog: [v0.8.1...v0.9.0](https://github.com/sentdm/sent-dm-python/compare/v0.8.1...v0.9.0)

### Features

* **api:** api update ([4047feb](https://github.com/sentdm/sent-dm-python/commit/4047febb44ed8aaf7fa8fc6dad948395d495defa))

## 0.8.1 (2026-03-11)

Full Changelog: [v0.8.0...v0.8.1](https://github.com/sentdm/sent-dm-python/compare/v0.8.0...v0.8.1)

### Chores

* **ci:** bump uv version ([d78a321](https://github.com/sentdm/sent-dm-python/commit/d78a321a68d21ef2c3d2b026a300f08676cb763c))
* **ci:** skip uploading artifacts on stainless-internal branches ([bea8db4](https://github.com/sentdm/sent-dm-python/commit/bea8db458b817c77e4a0fbb3c2dbe2ec0a49a1e0))
* **internal:** codegen related update ([2d412a1](https://github.com/sentdm/sent-dm-python/commit/2d412a10404c8b67d8b078122d1bce7fc7428a01))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([99f2ac4](https://github.com/sentdm/sent-dm-python/commit/99f2ac4367e0e62c9ad06e95c535080e928fd5a7))
* **internal:** refactor authentication internals ([5b5b2e3](https://github.com/sentdm/sent-dm-python/commit/5b5b2e32d87fc7447fd435f9db4f41ce8bccab24))

## 0.8.0 (2026-02-18)

Full Changelog: [v0.7.0...v0.8.0](https://github.com/sentdm/sent-dm-python/compare/v0.7.0...v0.8.0)

### Features

* **api:** manual updates ([360738f](https://github.com/sentdm/sent-dm-python/commit/360738fed511bd249fb75d9c1c263c28964a0e15))
* **api:** manual updates ([3635da5](https://github.com/sentdm/sent-dm-python/commit/3635da501ca023b5fe35f55946189a84933a9c54))
* **api:** manual updates ([c839787](https://github.com/sentdm/sent-dm-python/commit/c839787873794ed14357133cdc4eea6b97bbe422))

## 0.7.0 (2026-02-16)

Full Changelog: [v0.6.2...v0.7.0](https://github.com/sentdm/sent-dm-python/compare/v0.6.2...v0.7.0)

### Features

* **api:** manual updates ([cfc1149](https://github.com/sentdm/sent-dm-python/commit/cfc1149490464e063d4b8e5240615b265ee1e1f3))

## 0.6.2 (2026-02-16)

Full Changelog: [v0.6.1...v0.6.2](https://github.com/sentdm/sent-dm-python/compare/v0.6.1...v0.6.2)

### Chores

* format all `api.md` files ([0487ff9](https://github.com/sentdm/sent-dm-python/commit/0487ff9ccc71444812022cfc0ab63bc7359d85d2))

## 0.6.1 (2026-02-12)

Full Changelog: [v0.6.0...v0.6.1](https://github.com/sentdm/sent-dm-python/compare/v0.6.0...v0.6.1)

### Chores

* **internal:** fix lint error on Python 3.14 ([ad77df0](https://github.com/sentdm/sent-dm-python/commit/ad77df0f31ffcb2a91ec062c64f06d9c3b784050))

## 0.6.0 (2026-02-12)

Full Changelog: [v0.5.1...v0.6.0](https://github.com/sentdm/sent-dm-python/compare/v0.5.1...v0.6.0)

### Features

* **api:** api update ([2fca748](https://github.com/sentdm/sent-dm-python/commit/2fca74838491701a13972a88ea35b15fa993c78c))

## 0.5.1 (2026-02-10)

Full Changelog: [v0.5.0...v0.5.1](https://github.com/sentdm/sent-dm-python/compare/v0.5.0...v0.5.1)

### Chores

* **internal:** bump dependencies ([2ad24e0](https://github.com/sentdm/sent-dm-python/commit/2ad24e0e1c74d4706996b0fa5ae648e236c5c5b7))

## 0.5.0 (2026-01-30)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/sentdm/sent-dm-python/compare/v0.4.0...v0.5.0)

### Features

* **client:** add custom JSON encoder for extended type support ([f307d02](https://github.com/sentdm/sent-dm-python/commit/f307d02dc15c86ea022ff03b2e3d7583a9a0a56a))

## 0.4.0 (2026-01-28)

Full Changelog: [v0.3.0...v0.4.0](https://github.com/sentdm/sent-dm-python/compare/v0.3.0...v0.4.0)

### Features

* **api:** manual updates ([d514396](https://github.com/sentdm/sent-dm-python/commit/d514396d49b8b0988207dbb2135fb9fbc52407fd))

## 0.3.0 (2026-01-28)

Full Changelog: [v0.2.0...v0.3.0](https://github.com/sentdm/sent-dm-python/compare/v0.2.0...v0.3.0)

### Features

* **api:** manual updates ([e02db1d](https://github.com/sentdm/sent-dm-python/commit/e02db1d8c3d8a1626bb6b34330e6c5a182b2bd4a))

## 0.2.0 (2026-01-27)

Full Changelog: [v0.1.1...v0.2.0](https://github.com/sentdm/sent-dm-python/compare/v0.1.1...v0.2.0)

### Features

* **api:** manual updates ([b88b8e4](https://github.com/sentdm/sent-dm-python/commit/b88b8e4f6d42e4699c8a4f3e7f4065e742353820))

## 0.1.1 (2026-01-27)

Full Changelog: [v0.1.0...v0.1.1](https://github.com/sentdm/sent-dm-python/compare/v0.1.0...v0.1.1)

### Chores

* update SDK settings ([a712995](https://github.com/sentdm/sent-dm-python/commit/a712995ce16452fd8e30e519a766796c486370fa))

## 0.1.0 (2026-01-27)

Full Changelog: [v0.0.1...v0.1.0](https://github.com/sentdm/sent-dm-python/compare/v0.0.1...v0.1.0)

### Features

* **api:** manual updates ([5c655ad](https://github.com/sentdm/sent-dm-python/commit/5c655ad2d463283deb5857982bd52dc302f390aa))


### Chores

* update SDK settings ([ece63ca](https://github.com/sentdm/sent-dm-python/commit/ece63ca4e3e9228669d69b891b275da09e6e88d4))
