// Splunk's CommonJS builds mark their exports as ES modules. Vite can return
// that export object for a default import, while other loaders return the component.
export function splunkDefault<T>(value: T): T {
  if (value && typeof value === 'object' && '__esModule' in value &&
      value.__esModule === true && 'default' in value) {
    return value.default as T;
  }
  return value;
}
