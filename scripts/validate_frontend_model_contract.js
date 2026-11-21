#!/usr/bin/env node

const fs = require("fs");
const path = require("path");

const root =
    path.resolve(__dirname, "..");

const sharedSchemaPath =
    path.join(root, "ml", "shared", "feature_schema.json");

const modelDir =
    process.argv[2] ||
    path.join(root, "frontend", "public", "models", "v1");

function fail(message) {
    console.error(`ERROR: ${message}`);
    process.exit(1);
}

function readJson(file) {
    if (!fs.existsSync(file)) {
        fail(`Missing file: ${file}`);
    }

    return JSON.parse(
        fs.readFileSync(file, "utf8")
    );
}

function featureNamesFromSchema(schema) {
    return (schema.features || []).map(item => item.name);
}

const sharedSchema =
    readJson(sharedSchemaPath);

const browserSchema =
    readJson(path.join(modelDir, "feature_schema.json"));

const metadata =
    readJson(path.join(modelDir, "model_metadata.json"));

const normalization =
    readJson(path.join(modelDir, "normalization.json"));

const onnxPath =
    path.join(modelDir, "advanced_lstm.onnx");

if (!fs.existsSync(onnxPath)) {
    fail(`Missing ONNX model: ${onnxPath}`);
}

const sharedFeatures =
    featureNamesFromSchema(sharedSchema);

const browserFeatures =
    featureNamesFromSchema(browserSchema);

if (
    sharedSchema.schema_version !==
    browserSchema.schema_version
) {
    fail(
        `Browser model schema ${browserSchema.schema_version} does not match source ${sharedSchema.schema_version}. ` +
        "Rebuild dataset and run train_models.py to deploy fresh artifacts."
    );
}

if (
    sharedSchema.qoe_objective_version !==
    browserSchema.qoe_objective_version
) {
    fail("Browser model QoE objective does not match source schema");
}

if (
    JSON.stringify(sharedFeatures) !==
    JSON.stringify(browserFeatures)
) {
    fail("Browser feature_schema.json feature order differs from source schema");
}

if (
    JSON.stringify(normalization.feature_names || []) !==
    JSON.stringify(sharedFeatures)
) {
    fail("Browser normalization feature_names differ from source schema");
}

if (
    JSON.stringify(metadata.feature_order || []) !==
    JSON.stringify(sharedFeatures)
) {
    fail("Browser model_metadata feature_order differs from source schema");
}

if (
    metadata.qoe_objective_version !==
    sharedSchema.qoe_objective_version
) {
    fail("Browser model_metadata QoE objective differs from source schema");
}

const stateDim =
    metadata.training_config &&
    metadata.training_config.state_dim;

if (
    Number(stateDim) !==
    sharedFeatures.length
) {
    fail(
        `Browser model state_dim=${stateDim} but source schema has ${sharedFeatures.length} features`
    );
}

console.log(
    `OK: frontend model contract matches ${sharedSchema.schema_version}, window=${sharedSchema.window}, features=${sharedFeatures.length}`
);
